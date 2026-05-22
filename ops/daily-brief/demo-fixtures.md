# daily-brief · demo-fixtures

Mock-Daten für den Fall, dass keine MCP-Server konfiguriert sind. Damit läuft der Skill out-of-the-box durch und du kannst das Format prüfen, bevor du echte Datenquellen anhängst.

**Wenn diese Fixtures genutzt werden, muss der Output mit `[DEMO MODE]` am Anfang gekennzeichnet sein.**

---

## Mock: Calendar (heute, 22.05.2026, Donnerstag)

```json
[
  {
    "time": "09:30",
    "duration_min": 30,
    "title": "Daily Standup",
    "attendees": ["Team intern"],
    "type": "internal"
  },
  {
    "time": "11:00",
    "duration_min": 45,
    "title": "1:1 Lisa",
    "attendees": ["Lisa Becker"],
    "type": "internal"
  },
  {
    "time": "14:00",
    "duration_min": 60,
    "title": "Schmidt GmbH · Re-Engagement",
    "attendees": ["Marcus Schmidt (CEO)", "Anna Vogel (CFO, neu)"],
    "type": "customer"
  },
  {
    "time": "16:00",
    "duration_min": 60,
    "title": "Angebot-Review Müller",
    "attendees": [],
    "type": "solo"
  }
]
```

## Mock: Calendar (morgen früh, 23.05.2026 00:00–10:00)

```json
[
  {
    "time": "08:00",
    "duration_min": 30,
    "title": "Wochen-Review",
    "attendees": [],
    "type": "solo"
  }
]
```

## Mock: Tasks

```json
[
  {
    "title": "Angebot Müller V3 raus (Lizenzfrage drin)",
    "project": "Sales · Müller GmbH",
    "due": "2026-05-22",
    "status": "open"
  },
  {
    "title": "Hiring-Entscheidung Senior Dev committen",
    "project": "Hiring",
    "due": "2026-05-22",
    "status": "open"
  },
  {
    "title": "Q2-Forecast updaten",
    "project": "Ops",
    "due": "2026-05-24",
    "status": "open"
  },
  {
    "title": "Newsletter Mai redigieren",
    "project": "Content",
    "due": "2026-05-27",
    "status": "open"
  }
]
```

## Mock: CRM Recent Activity (letzte 24h)

```json
[
  {
    "account": "Weber AG",
    "event": "LinkedIn-Reply von CTO Jonas Weber auf Februar-Outreach",
    "timestamp": "2026-05-21T18:42:00",
    "signal_strength": "high"
  },
  {
    "account": "Müller GmbH",
    "event": "Angebot V2 PDF geöffnet (3x in 2h, gestern Abend)",
    "timestamp": "2026-05-21T21:15:00",
    "signal_strength": "high"
  },
  {
    "account": "Schmidt GmbH",
    "event": "Neuer Stakeholder hinzugefügt: Anna Vogel (CFO)",
    "timestamp": "2026-05-21T14:30:00",
    "signal_strength": "medium"
  },
  {
    "account": "Becker Consulting",
    "event": "E-Mail geöffnet (1x)",
    "timestamp": "2026-05-21T11:00:00",
    "signal_strength": "low"
  }
]
```

## Mock: Kontext-Threads (für CRM-Items)

- **Weber AG** · letzter Touchpoint Februar-Outreach mit Case-Study-Teaser · 3 Monate Stille · Reply ist ein starkes Signal
- **Müller GmbH** · Angebot V1 zu teuer, V2 mit Modul-Cut · Deadline morgen 23.05.
- **Schmidt GmbH** · 6 Wochen Stille nach März-Kickoff-Call · CFO-Add zeigt: Budget-Entscheidung läuft

---

## Hinweise zur Nutzung

- Diese Fixtures spiegeln einen realistischen Donnerstag — nicht zu voll, nicht zu leer
- "high signal" CRM-Events landen in der CRM-Section, "low" nicht (sonst Rauschen)
- Die Top-3-Logik im Beispiel-Output von `SKILL.md` ist exakt aus diesen Fixtures abgeleitet — gut zum Nachvollziehen
