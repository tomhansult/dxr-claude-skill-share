# Claude Skills · privater Marketplace

Mein privates Repo für Claude-Skills. Versioniert, geteilt zwischen meinen Maschinen, in 90 Sekunden auf einer neuen Kiste installiert.

## Install (90 Sekunden)

```bash
git clone <repo-url> claude-skills
cd claude-skills
./install.sh
# → Claude Code restart
```

Das war's. `install.sh` findet alle SKILL.md-Verzeichnisse, kopiert sie nach `~/.claude/skills/` und überschreibt bestehende Versionen.

### Audit vor Ausführen

```bash
cat install.sh
```

Lies kurz drüber bevor du fremden Bash-Code laufen lässt — auch wenn er von dir selbst stammt, auch in einem privaten Repo. 2 Minuten Lesezeit vs. 6 Stunden Forensik.

## Struktur

```
.
├── sales/          Akquise, Lead-Prep, Outreach, Angebote
├── service/        Onboarding, Support, Customer Success
├── content/        Writing, Recherche, Editorial
├── ops/            Tagesbrief, Forecasts, interne Routinen
└── install.sh
```

### Warum Department-Clustering?

Skills wachsen schnell auf 20+ Stück. Flach in `~/.claude/skills/` ist das ein Mülleimer. Im Repo aber will ich wissen: was gehört wozu, was kann ich beim nächsten Sales-Sprint rausziehen, was ist eigentlich Ops und vergammelt nur.

**Wichtig:** `install.sh` flachklopft die Struktur beim Kopieren — Claude Code sieht weiterhin nur `<skill-name>/`, nicht `<department>/<skill-name>/`. Das Department-Layer existiert nur im Repo, für mich.

## Skills (aktuell)

| Department | Skill | Was er tut |
|---|---|---|
| ops | [daily-brief](ops/daily-brief/) | Morgendlicher Brief: Top-3 Entscheidungen + Calendar + CRM-Signale |

## Neuen Skill hinzufügen

In Claude Code, im Projekt-Root:

```
/fast

Erstell mir einen neuen Skill: <name>.
Department: <sales|service|content|ops>/
Input: <was kriegt er rein>
Output: <was kommt raus>
Inkl. CUSTOMIZE.md (Paste-in-Prompt für Anpassung)
und demo-fixtures.md (läuft ohne MCP-Setup).
Update README mit dem neuen Skill in der Tabelle.
```

Danach: `./install.sh` + Restart.

`/fast` weil das Scaffolding mechanisch ist — kein Thinking nötig, einfach raushauen.

## Updates ziehen

```bash
git pull
./install.sh
# → Restart Claude Code
```

`install.sh` ist idempotent — überschreibt bestehende Skills sauber. Du siehst `↻` statt `✓` für überschriebene.

## Warum dieses Repo PRIVATE ist

Drei Gründe:

1. **DSGVO.** Skills referenzieren Tool-Setups, manchmal mit Kunden- oder Mitarbeiter-Namen in Beispielen. Selbst wenn nicht — die `CUSTOMIZE.md`-Workflows haben das Potenzial, bei aktiver Nutzung kundenbezogene Daten zu absorbieren. Public ist hier kein Risiko, das man eingeht, ohne es bewusst zu trennen.
2. **IP.** Ein Skill ist destilliertes Wissen, oft aus Jahren Praxis. Das einfach öffentlich auf Github zu schmeißen ist Geschenk-Verteilung, ohne Plan.
3. **Customer-Daten.** Sobald ich Demo-Fixtures durch echte ersetze (oder vergesse, das zu trennen), darf das nicht in einem public Repo landen.

→ Wenn ich einen Skill irgendwann teilen will, fork ich ihn bewusst raus in ein Public-Repo. Default ist private.

## API-Keys gehören NICHT in Skill-Files

Niemals. Keys gehören in:
- `~/.claude/settings.json` (für Claude Code MCP-Server)
- Environment-Variablen (`.env`, niemals committed)
- macOS Keychain / Secrets-Manager

Wenn ein Skill einen Key braucht, referenziert er ihn (z.B. `$OPENAI_API_KEY`) — er enthält ihn nicht. Das gilt auch in `demo-fixtures.md` und `CUSTOMIZE.md`.

Bei jedem Commit: `git diff` checken. Wenn irgendwas wie ein Key aussieht (lange Strings mit Bindestrichen oder `sk-...`) → STOP, rauswerfen, `git reset`, neu committen.
