---
name: daily-brief
description: Morgendlicher Tagesbrief — zieht Calendar, Tasks und letzte CRM-Aktivität zusammen und liefert die Top-3 Entscheidungen für den Tag plus einen kompakten Kalender-Überblick.
trigger-phrases:
  - "daily brief"
  - "tagesbrief"
  - "was steht heute an"
  - "morning brief"
  - "starte den tag"
---

# daily-brief

## Was der Skill tut

Sammelt morgens drei Datenquellen ein und destilliert sie auf eine A4-Seite, die in 60 Sekunden lesbar ist:

1. **Calendar** (heute + morgen früh) — Meetings, Konflikte, Pufferzeiten
2. **Tasks** (offen, fällig heute/diese Woche) — was wirklich heute passieren muss
3. **CRM Recent Activity** (letzte 24h) — Leads, die sich bewegt haben, offene Threads, die kalt werden

Output ist nicht ein Dump dieser drei Quellen. Output sind die **Top-3 Entscheidungen für den Tag** — wo der größte Hebel liegt — plus ein Calendar-Brief mit Vorbereitungs-Triggern.

## Wann der Skill triggert

Nutze, wenn der User morgens fragt:
- "daily brief" / "tagesbrief" / "morning brief"
- "was steht heute an"
- "starte den tag" / "starte den tag mit mir"

Auch ohne explizite Phrase, wenn der User um eine Tages-Übersicht bittet UND es vor 11:00 lokaler Zeit ist.

## Datenquellen

| Quelle | Tool | Zeitraum |
|---|---|---|
| Calendar | Google Calendar MCP | heute + morgen 00:00–10:00 |
| Tasks | (Provider in CUSTOMIZE.md anpassen) | offen, fällig ≤ 7 Tage |
| CRM | (Provider in CUSTOMIZE.md anpassen) | letzte 24h |

Wenn ein Tool nicht verfügbar ist: skip mit einer Zeile Hinweis, nicht abbrechen. Der Brief muss auch funktionieren, wenn nur Calendar da ist.

## Wenn Daten fehlen

Kein MCP-Setup vorhanden? Fall back auf `demo-fixtures.md` und kennzeichne den Output mit `[DEMO MODE]` am Anfang. So sieht der User sofort, dass das nicht echte Daten sind.

## Output-Format

Strikt nach diesem Template. Keine Einleitung, kein "Hier ist dein Brief":

```
# Tagesbrief · {{Wochentag, DD.MM.YYYY}}

## Top 3 Entscheidungen heute

1. **{{Entscheidung}}** — {{1 Satz Kontext, warum das heute relevant ist}}
2. **{{Entscheidung}}** — {{Kontext}}
3. **{{Entscheidung}}** — {{Kontext}}

## Kalender

- **{{HH:MM}}** {{Titel}} · {{Wer}} · Vorbereitung: {{1 Satz oder "nichts"}}
- **{{HH:MM}}** {{Titel}} · {{Wer}} · Vorbereitung: {{...}}
- ...

⚠️ Konflikte: {{aufzählen, oder "keine"}}
🪟 Freie Blöcke: {{HH:MM–HH:MM}} ({{Dauer}})

## CRM · Bewegung in den letzten 24h

- **{{Lead/Account}}** · {{was passiert ist}} · Next: {{vorgeschlagene Action oder "warten"}}
- ...

## Tasks · Fällig heute

- [ ] {{Task}} ({{Projekt}})
- [ ] {{Task}}

## Tasks · Fällig diese Woche, aber heute angehbar

- [ ] {{Task}} — {{warum heute Sinn ergibt}}
```

## Beispiel-Output (mit demo-fixtures)

```
# Tagesbrief · Donnerstag, 22.05.2026

## Top 3 Entscheidungen heute

1. **Müller GmbH Angebot finalisieren** — Deadline morgen, letzte Info-Lücke ist die Lizenzfrage. Klären oder annehmen und liefern.
2. **Schmidt-Call vorbereiten (14:00)** — Re-Engagement nach 6 Wochen Stille. Anchor: ihre Q1-Zahlen, die letzte Woche public wurden.
3. **Hiring-Entscheidung Senior Dev** — Beide Finalisten gleich stark. Heute committen oder Prozess riskiert in nächste Woche zu rutschen.

## Kalender

- **09:30** Daily Standup · Team · Vorbereitung: nichts
- **11:00** 1:1 Lisa · intern · Vorbereitung: ihre Quartalsziele rauslegen
- **14:00** Schmidt GmbH · Marcus Schmidt · Vorbereitung: ihre Q1-Zahlen, offene Threads aus März-Thread
- **16:00** Angebot-Review Müller · solo · Vorbereitung: Lizenzfrage geklärt haben

⚠️ Konflikte: keine
🪟 Freie Blöcke: 12:00–14:00 (2h), 17:00–18:30 (1.5h)

## CRM · Bewegung in den letzten 24h

- **Weber AG** · LinkedIn-Reply von CTO auf Februar-Outreach · Next: heute Antwort mit Case-Study-Link
- **Müller GmbH** · Angebot V2 wurde geöffnet (3x) · Next: morgen follow-up wenn keine Antwort
- **Schmidt GmbH** · neuer Stakeholder hinzugefügt (CFO) · Next: in heutigem Call ansprechen

## Tasks · Fällig heute

- [ ] Angebot Müller V3 raus (Lizenzfrage drin)
- [ ] Hiring-Entscheidung committen

## Tasks · Fällig diese Woche, aber heute angehbar

- [ ] Q2-Forecast updaten — vor Schmidt-Call sinnvoll, Zahlen sind frisch im Kopf
```

## Verhalten

- **Lang ist falsch.** Wenn der Brief länger als 40 Zeilen wird, ist die Priorisierung kaputt — kürzen, nicht erweitern.
- **Top-3 sind Entscheidungen, keine To-Dos.** "E-Mail an X schreiben" ist ein Task, kein Top-3-Punkt. "Ob X dieses Quartal abgeschlossen wird" ist eine Entscheidung.
- **Calendar ist faktisch.** Hier wird nicht interpretiert, nur aufgelistet mit Vorbereitungs-Trigger.
- **CRM ist signal, nicht log.** Nur Bewegungen, die eine Reaktion erfordern oder ein Signal sind — nicht jeder geöffneten E-Mail.
