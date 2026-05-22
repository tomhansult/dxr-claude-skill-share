# daily-brief · auf deine Agentur anpassen

Du hast `daily-brief` frisch installiert. Bevor du ihn produktiv nutzt, passe ihn an dein Setup an — sonst zieht er Daten aus Tools, die du nicht hast, in einem Ton, der nicht deiner ist.

## So funktioniert's

1. Öffne Claude Code in diesem Projekt
2. Kopier den Paste-in-Prompt unten in den Chat
3. Beantworte die 4 Fragen
4. Claude rewriteet `SKILL.md` für dein Setup
5. `./install.sh` ausführen, Claude Code restart, fertig

---

## Paste-in-Prompt

```
Ich will den daily-brief Skill auf mein Setup anpassen.
Stell mir der Reihe nach diese 4 Fragen (eine nach der anderen,
warte auf meine Antwort, dann nächste):

1. **Tools** — Welches CRM nutze ich (Close, HubSpot, Pipedrive, Salesforce, anderes)?
   Welcher Task-Manager (Linear, Notion, Todoist, ClickUp, anderes)?
   Welcher Calendar (Google, Outlook)?
   Wenn ein MCP-Server für eines davon fehlt, sag's mir.

2. **Team-Namen** — Wer ist im Team und wer ist extern/Kunde?
   Brauche ich das im Brief sichtbar markiert? (z.B. interne 1:1s anders behandeln als Customer-Calls)

3. **Voice** — Wie schreib ich selbst Briefings?
   Nüchtern-direkt? Mit Emojis? Mit Bullet-Points oder Fließtext?
   Gib mir 2-3 Sätze als Beispiel wie es klingen soll.

4. **Top-3-Logik** — Was zählt für mich als "Entscheidung"?
   Beispiele: Deadlines diese Woche, Deals über X EUR, Hiring-Themen,
   Themen wo ich mehr als 1 Tag dran sitze. Gib mir 3-4 Kategorien.

Nachdem ich alle 4 beantwortet habe:
- Rewrite ops/daily-brief/SKILL.md mit meinen Antworten
- Behalte das Output-Format-Template, aber pass Voice & Datenquellen-Tabelle an
- Update die trigger-phrases falls ich andere Wörter nutze
- Zeig mir den Diff bevor du speicherst
```

---

## Was du danach hast

- `SKILL.md` mit deinen echten Tool-Namen statt Platzhaltern
- Voice passt zu deinem Schreibstil (nicht Claudes Default-Ton)
- Top-3-Logik weiß, was für dich wichtig ist — nicht generische "Entscheidungen"

## Was du NICHT verändern solltest

- **Das Output-Format-Template.** Die feste Struktur ist der Grund, warum der Brief in 60 Sekunden lesbar ist. Wenn du das aufweichst, hast du wieder einen Daten-Dump.
- **Das Output-Beispiel.** Das ist der Ankerpunkt für die Qualität.

## Wenn du mehrere Setups hast (z.B. Agentur + Privat)

Duplizier den Skill: `ops/daily-brief-agentur/` und `ops/daily-brief-privat/`. Beide bekommen eigene `SKILL.md` mit eigenen Trigger-Phrasen ("agentur brief" vs. "privat brief"). `install.sh` zieht beide nach `~/.claude/skills/`.
