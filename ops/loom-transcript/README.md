# Loom Transcript Skill

**Problem das wir lösen**: Jedes Mal wenn jemand im Team einen Loom-Link an Claude schickt, musste man bisher auf den Link klicken, "Copy Transcript" drücken und manuell rüberkopieren. Spart pro Person 30-60 Min pro Tag.

**Was der Skill macht**: Loom-Link in Chat → Claude zieht das Transcript automatisch. Punkt.

## Setup (einmalig, durch Workspace-Owner)

1. **Allowed Domains erweitern** in `claude.ai/settings/capabilities`:
   - Network egress auf "Package managers + specific domains"
   - Adden: `www.loom.com` und `cdn.loom.com`
2. **Skills enablen** in `claude.ai/settings/skills`
3. Diesen Skill als ZIP hochladen → "Provision to organization"

## Nutzung

Einfach Loom-Link in Chat:

```
Yo Claude, hier das Onboarding-Video — pack mir die wichtigsten Punkte als
Checkliste:
https://www.loom.com/share/<id>
```

Oder beim Slack/Notion/Drive-Scan: wenn Claude einen Loom-Link findet und Kontext braucht, zieht er das Transcript automatisch.

## Output-Modi

- **text** (Default): Cleaner Fließtext
- **timestamped**: Mit `[mm:ss]` Markern — gut wenn ihr auf konkrete Stellen referenzieren wollt
- **json**: Strukturiert für weiterverarbeitung

User kann das durch natürliche Sprache steuern: "zieh mir das Transcript mit Timestamps" → Claude nutzt `--format timestamped`.

## Limits

- ✅ Funktioniert: Public Loom-Links (Standard share-Links)
- ❌ Funktioniert nicht: Password-protected Videos, private Workspace-Looms
- ❌ Funktioniert nicht: Loom-Links wo der Owner Transcripts deaktiviert hat

## Wie es technisch läuft

Script callt Looms internen GraphQL-Endpoint `FetchVideoTranscript`, kriegt eine signed CDN-URL zur WebVTT-Datei zurück, lädt die runter, parst die Segments. Kein API-Key, kein Drittanbieter, keine Kosten.

## Files

- `SKILL.md` – Trigger-Logik die Claude nutzt
- `scripts/get_transcript.py` – Standalone Python-Script (pure stdlib, keine Dependencies)
