#!/usr/bin/env python3
"""
Loom Transcript Extractor.

Zieht das öffentliche Transcript eines Loom-Videos über Looms GraphQL API
und die WebVTT-Caption-Datei vom CDN. Kein API-Key, kein Login, kein Apify.

Voraussetzung: Die Anthropic Org muss `www.loom.com` und `cdn.loom.com` in
den Allowed Domains haben (Org-Settings → Capabilities → Allow network egress).

Usage:
    python3 get_transcript.py <loom-url-or-id> [--format text|timestamped|json]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from typing import Any

GRAPHQL_URL = "https://www.loom.com/graphql"
APOLLO_VERSION = "45a5bd4"  # synced from yt-dlp loom extractor

# Diese GraphQL-Query ist 1:1 die, die Looms Web-Client selbst feuert,
# wenn man im Browser auf "Transcript" klickt.
FETCH_TRANSCRIPT_QUERY = (
    "query FetchVideoTranscript($videoId: ID!, $password: String) {\n"
    "  fetchVideoTranscript(videoId: $videoId, password: $password) {\n"
    "    ... on VideoTranscriptDetails {\n"
    "      id\n"
    "      video_id\n"
    "      source_url\n"
    "      captions_source_url\n"
    "      __typename\n"
    "    }\n"
    "    ... on GenericError {\n"
    "      message\n"
    "      __typename\n"
    "    }\n"
    "    __typename\n"
    "  }\n"
    "}\n"
)


def extract_video_id(url_or_id: str) -> str:
    """Akzeptiert ganzen Loom-Link, /embed/, /share/, oder nackte ID."""
    s = url_or_id.strip()
    # Schon eine nackte ID? 32-stelliger Hex-String.
    if re.fullmatch(r"[a-f0-9]{32}", s):
        return s
    # Sonst aus der URL extrahieren
    m = re.search(r"loom\.com/(?:share|embed)/([a-f0-9]{32})", s)
    if not m:
        raise SystemExit(f"ERROR INVALID_URL: Konnte keine Loom-Video-ID aus '{url_or_id}' extrahieren.")
    return m.group(1)


def graphql_fetch_transcript_urls(video_id: str) -> dict[str, Any]:
    """Hit den GraphQL-Endpoint, gib das Transcript-Detail-Object zurück."""
    payload = json.dumps(
        {
            "operationName": "FetchVideoTranscript",
            "variables": {"videoId": video_id, "password": None},
            "query": FETCH_TRANSCRIPT_QUERY,
        },
        separators=(",", ":"),
    ).encode()

    req = urllib.request.Request(
        GRAPHQL_URL,
        data=payload,
        method="POST",
        headers={
            "Accept": "application/json",
            "Content-Type": "application/json",
            "Origin": "https://www.loom.com",
            "Referer": f"https://www.loom.com/share/{video_id}",
            "x-loom-request-source": f"loom_web_{APOLLO_VERSION}",
            "apollographql-client-name": "web",
            "apollographql-client-version": APOLLO_VERSION,
            "graphql-operation-name": "FetchVideoTranscript",
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
        },
    )

    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")[:300]
        low = body.lower()
        if e.code == 403 and ("blocked-by-allowlist" in low or "not in allowlist" in low or "host_not_allowed" in low):
            raise SystemExit("ERROR PROXY_BLOCKED: Loom-Domains nicht in Allowed Domains der Anthropic-Org. Owner muss www.loom.com & cdn.loom.com in claude.ai/settings/capabilities → Allow network egress adden.")
        raise SystemExit(f"ERROR HTTP_{e.code}: GraphQL fehlgeschlagen. Body: {body}")
    except urllib.error.URLError as e:
        msg = str(e.reason)
        if "blocked-by-allowlist" in msg.lower() or "403" in msg:
            raise SystemExit("ERROR PROXY_BLOCKED: Loom-Domains nicht in Allowed Domains. Owner muss www.loom.com & cdn.loom.com in claude.ai/settings/capabilities adden.")
        raise SystemExit(f"ERROR NETWORK: {e.reason}")

    node = (data or {}).get("data", {}).get("fetchVideoTranscript") or {}
    typename = node.get("__typename")

    if typename == "GenericError":
        msg = (node.get("message") or "").lower()
        if "password" in msg:
            raise SystemExit(f"ERROR PASSWORD_PROTECTED: {node.get('message')}")
        if "not found" in msg or "does not exist" in msg:
            raise SystemExit(f"ERROR NOT_FOUND: {node.get('message')}")
        raise SystemExit(f"ERROR GRAPHQL: {node.get('message')}")

    if typename != "VideoTranscriptDetails":
        raise SystemExit(f"ERROR NO_TRANSCRIPT: Loom hat (noch) kein Transcript für dieses Video. Antwort: {data}")

    return node


def fetch_vtt(url: str) -> str:
    """Lädt die WebVTT- oder JSON-Caption-Datei vom Loom-CDN."""
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "*/*",
            "Origin": "https://www.loom.com",
            "Referer": "https://www.loom.com/",
            "User-Agent": "Mozilla/5.0",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        raise SystemExit(f"ERROR CDN_HTTP_{e.code}: Konnte Caption-Datei nicht laden ({url}).")
    except urllib.error.URLError as e:
        raise SystemExit(f"ERROR CDN_NETWORK: {e.reason}")


def parse_vtt(vtt: str) -> list[dict[str, str]]:
    """Parst eine WebVTT-Datei in eine Liste von {start, end, text}-Segments.

    Loom liefert zwei Formate: WebVTT (`source_url`) oder rohes JSON (`captions_source_url`).
    """
    text = vtt.strip()

    # Fall A: JSON-Format (Loom gibt manchmal direkt JSON aus)
    if text.startswith("{") or text.startswith("["):
        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            data = None
        if isinstance(data, list):
            return [
                {
                    "start": str(seg.get("start_time", seg.get("startTime", ""))),
                    "end": str(seg.get("end_time", seg.get("endTime", ""))),
                    "text": (seg.get("value") or seg.get("text") or "").strip(),
                }
                for seg in data
                if (seg.get("value") or seg.get("text"))
            ]
        if isinstance(data, dict) and "segments" in data:
            return [
                {
                    "start": str(seg.get("start_time", "")),
                    "end": str(seg.get("end_time", "")),
                    "text": (seg.get("value") or seg.get("text") or "").strip(),
                }
                for seg in data["segments"]
                if (seg.get("value") or seg.get("text"))
            ]

    # Fall B: WebVTT-Format
    segments: list[dict[str, str]] = []
    blocks = re.split(r"\r?\n\r?\n", text)
    timestamp_re = re.compile(
        r"(\d{1,2}:\d{2}(?::\d{2})?\.\d{1,3})\s*-->\s*(\d{1,2}:\d{2}(?::\d{2})?\.\d{1,3})"
    )
    for block in blocks:
        lines = [ln.strip() for ln in block.splitlines() if ln.strip()]
        if not lines:
            continue
        ts_match = None
        ts_idx = -1
        for i, ln in enumerate(lines):
            m = timestamp_re.search(ln)
            if m:
                ts_match = m
                ts_idx = i
                break
        if not ts_match:
            continue
        text_lines = lines[ts_idx + 1 :]
        if not text_lines:
            continue
        cleaned = " ".join(text_lines)
        # WebVTT-Tags wie <v Speaker> oder <c> rausfiltern
        cleaned = re.sub(r"<[^>]+>", "", cleaned).strip()
        if cleaned:
            segments.append(
                {"start": ts_match.group(1), "end": ts_match.group(2), "text": cleaned}
            )
    return segments


def to_seconds(ts: str) -> float:
    """Konvertiert 'HH:MM:SS.mmm' oder 'MM:SS.mmm' nach Sekunden."""
    if not ts:
        return 0.0
    try:
        return float(ts)
    except ValueError:
        pass
    parts = ts.split(":")
    try:
        if len(parts) == 3:
            h, m, s = parts
            return int(h) * 3600 + int(m) * 60 + float(s)
        if len(parts) == 2:
            m, s = parts
            return int(m) * 60 + float(s)
    except (ValueError, IndexError):
        return 0.0
    return 0.0


def format_mmss(seconds: float) -> str:
    seconds = max(0, int(seconds))
    return f"{seconds // 60:02d}:{seconds % 60:02d}"


def render(segments: list[dict[str, str]], fmt: str, video_id: str) -> str:
    if fmt == "json":
        return json.dumps(
            {"video_id": video_id, "segments": segments},
            ensure_ascii=False,
            indent=2,
        )
    if fmt == "timestamped":
        return "\n".join(
            f"[{format_mmss(to_seconds(s['start']))}] {s['text']}" for s in segments
        )
    # Default: text — Segmente joinen, doppelte Spaces killen
    joined = " ".join(s["text"] for s in segments)
    return re.sub(r"\s+", " ", joined).strip()


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract Loom video transcripts.")
    parser.add_argument("url_or_id", help="Loom share URL or 32-char video ID")
    parser.add_argument(
        "--format",
        choices=["text", "timestamped", "json"],
        default="text",
        help="Output format (default: text)",
    )
    args = parser.parse_args()

    video_id = extract_video_id(args.url_or_id)
    details = graphql_fetch_transcript_urls(video_id)

    # source_url ist meistens WebVTT (komplett gerendert), captions_source_url
    # ist das interne JSON-Format. Wir versuchen erst source_url, dann fallback.
    transcript_url = details.get("source_url") or details.get("captions_source_url")
    if not transcript_url:
        raise SystemExit("ERROR NO_TRANSCRIPT: Loom returned no transcript URLs.")

    raw = fetch_vtt(transcript_url)
    segments = parse_vtt(raw)
    if not segments:
        # Letzter Fallback: andere URL probieren
        other = details.get("captions_source_url") if transcript_url == details.get("source_url") else details.get("source_url")
        if other and other != transcript_url:
            raw = fetch_vtt(other)
            segments = parse_vtt(raw)
    if not segments:
        raise SystemExit("ERROR EMPTY_TRANSCRIPT: Caption-Datei geladen, aber keine Segmente extrahierbar.")

    print(render(segments, args.format, video_id))
    return 0


if __name__ == "__main__":
    sys.exit(main())
