<!-- Translated from README.md. The English README is the source of truth. -->
<div align="center">

<img src="../assets/logo.svg" alt="kill-or-build Logo: ein rotes Kreuz für Kill und ein grüner Haken für Build" width="140">

# kill-or-build

**Ist deine Geschäftsidee deine Zeit wert? Finde es heraus, bevor du sie baust.**

Dein KI-Agent recherchiert den Markt wie jemand vor Ort: jeder Konkurrent mit Link und Preis, Plattformen, die es schon anbieten,<br />
Regeln, die es blockieren könnten, und die Lücken, die niemand bedient. Dann trifft ein Skript die Entscheidung, nicht die KI: weitermachen, auf eine Lücke umschwenken, tiefer graben oder aufhören.

[![GitHub-Sterne](https://img.shields.io/github/stars/ahmedelakkad/kill-or-build?style=flat-square&logo=github)](https://github.com/ahmedelakkad/kill-or-build/stargazers)
[![Tests](https://img.shields.io/github/actions/workflow/status/ahmedelakkad/kill-or-build/tests.yml?branch=main&style=flat-square&label=tests)](https://github.com/ahmedelakkad/kill-or-build/actions/workflows/tests.yml)
[![MIT-Lizenz](https://img.shields.io/badge/license-MIT-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-3776ab?style=flat-square&logo=python&logoColor=white)](../../docs/INSTALL.md#before-you-start)
[![skills.sh](https://img.shields.io/badge/skills.sh-listed-6e40c9?style=flat-square)](https://skills.sh/ahmedelakkad/kill-or-build/kill-or-build)
[![Contributions welcome](https://img.shields.io/badge/contributions-welcome-30a46c?style=flat-square)](../../CONTRIBUTING.md)

<sub>[English](../../README.md) · [简体中文](README_zh.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [Français](README_fr.md) · **Deutsch** · [Русский](README_ru.md) · [Türkçe](README_tr.md) · [العربية](README_ar.md) · [Bahasa Indonesia](README_id.md) · [हिन्दी](README_hi.md)</sub>

<a href="../../docs/INSTALL.md"><img alt="Loslegen" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="../../docs/USAGE.md"><img alt="Anleitung" src="https://img.shields.io/badge/Usage%20guide-30A46C?style=for-the-badge" height="40"></a>

<img src="../../docs/assets/demo.gif" alt="kill-or-build demo" width="820">

</div>

kill-or-build ist ein Agent-Skill, der die Marktrecherche erledigt, bevor du dich auf eine Idee festlegst. Dein Agent sucht so, wie Käufer vor Ort suchen, in ihren Sprachen, und hält jeden Konkurrenten mit Link, Preis und Anzeichen für echte Nutzung fest. Er prüft, ob eine Plattform, die der Käufer schon nutzt, die Funktion bereits hat, ob ein einzelner Anbieter den Markt beherrscht, ob Regeln es verhindern und wo die unbedienten Lücken liegen. Danach macht ein kleines Python-Skript aus diesen Belegen ein Urteil, damit die Antwort nicht von der Laune der KI abhängt. Jede Idee landet auf demselben Leaderboard, so kannst du mehrere auf einmal vergleichen.

Nutze es, um eine neue Idee zu prüfen, eine Liste von Ideen zu vergleichen, die Konkurrenz für ein Produkt zu erfassen, das du schon betreibst, eine Lücke in einem überfüllten Markt zu finden oder ein Land zu prüfen, bevor du dorthin expandierst. Weitere Einsatzmöglichkeiten findest du unten unter „Auch nützlich für“.

Ideen werden nur bei harten Belegen getötet. Konkurrenz allein reicht nie: Ein überfüllter Markt bekommt CROWDED (Leute zahlen dafür, du brauchst einen Vorsprung oder einen besseren Ansatz). Dann gräbt es nach dem, worüber sich die Kunden der Konkurrenz noch beschweren, macht aus diesen Problemen neue Ansätze, prüft die stärksten als eigene Ideen und nennt einen günstigen Test, den du vor dem Bauen machst. Ein überfüllter Markt mit einer belegten Lücke bekommt PIVOT.

Es funktioniert mit Hermes Agent, Claude Code, Codex, OpenCode, Gemini CLI, Cursor, GitHub Copilot und jedem anderen Agenten, der eine `SKILL.md` lesen, im Web suchen und Python ausführen kann.

```bash
npx skills add ahmedelakkad/kill-or-build
```

In Claude Code kannst du es auch als Plugin installieren:

```text
/plugin install kill-or-build --marketplace ahmedelakkad/kill-or-build
```

Dann frag deinen Agenten:

```text
kill-or-build: Mahnwesen für offene Rechnungen von Freelancern in Großbritannien
```

Neu hier? Die [Installationsanleitung](../../docs/INSTALL.md) deckt jeden unterstützten Agenten ab, und die [Nutzungsanleitung](../../docs/USAGE.md) erklärt, wie du die Ergebnisse liest.

---

## Warum noch ein Ideen-Validator?

Die meisten Ideen-Validatoren lassen ein LLM deine Idee mit einer Note bis 10 bewerten. Diese Noten sind aufgebläht: Fast alles landet bei 7 oder 8, und die Konkurrenz wird weggemittelt. kill-or-build geht andersherum vor. Es versucht, die Idee zu killen, und die Idee überlebt nur, wenn die Suche das nicht schafft.

| Typischer Validator | kill-or-build |
|---|---|
| Ein LLM vergibt eine Note bis 10 | Keine Note. Ein Skript berechnet das Urteil aus den erfassten Belegen |
| „Es gibt einige Konkurrenten“ | Zählt aktive Konkurrenten, die dieselbe Aufgabe an denselben Käufer verkaufen, einen pro Firma |
| Sucht auf Englisch | Sucht in den Sprachen der Käufer und auf lokalen Marktplätzen, in App-Stores, Jobbörsen und Finanzierungsnews |
| Eine gescheiterte Suche gilt als „keine Konkurrenz“ | Eine gescheiterte oder blockierte Suche zählt als unbekannt, nie als leerer Markt |
| Überfüllt heißt tot | Überfüllt heißt CROWDED: Die Nachfrage ist belegt, und es zeigt, wo noch Platz ist. Es findet, worüber sich Kunden noch beschweren, prüft die Ansätze, die daraus entstehen, und nennt den günstigen Test, der das klärt. Ein belegtes unversorgtes Segment heißt PIVOT |
| Gibt dir recht | Jedes KILL braucht ein umgekehrtes Premortem und das stärkste Argument dagegen |
| Rät, wer du bist | Fragt, was du oder deine Firma wirklich mitbringen, und nimmt nie etwas an. Ein belegter Vorteil (Kunden, Bezugsquellen, Publikum) hebt die Idee im Ranking, ohne das Urteil zu verbiegen |

## So funktioniert es

```text
deine Idee
   │
   ▼
1. Aufnahme    bis zu 5 kurze Fragen: wer zahlt, welche Aufgabe, welche Regionen, was du mitbringst
   │
   ▼
2. Suche       globale Basis + Regionspakete, in den Sprachen jeder Region
   │           Ebenen: Konkurrenten, Alternativen, Workarounds, Plattformen,
   │                   Marktplätze, Finanzierung, Fehlschläge, Regulierung
   ▼
3. Erfassen    evidence.csv  (jeder Konkurrent, Preis, Verbreitungssignal, mit URL)
   │           searches.csv  (jede Suche und jeder Abruf, Fehlschläge inklusive)
   ▼
4. Bewerten    check.json: Kill-Flags mit Verweis auf Beleg-IDs, Einstiegsnische,
   │           Gründervorteil, nächster Test, Premortem, Gegenrede
   │           überfüllt: Probleme, die Kunden noch haben → 3 bis 5 Ansätze
   │                      → die besten 2 als eigene Ideen geprüft
   ▼
5. Berechnen   kob.py verdict  →  KILL / PIVOT / CROWDED / UNKNOWN / SURVIVES
   │
   ▼
6. Ranking     kob.py board    →  LEADERBOARD.md
```

Der Agent sucht und liest. Das Skript urteilt, deshalb lässt sich das Urteil nicht schönreden.

## Urteile

| Urteil | Bedeutung | Was als Nächstes tun |
|---|---|---|
| **KILL** | Ein harter Blocker ist mit Quellen bestätigt: Eine Plattform, die der Käufer nutzt, liefert es, ein Anbieter beherrscht die Aufgabe, eine Regel, an der du nicht vorbeikommst, oder es ist Arbeitszeit statt Produkt | Archivieren und notieren, was dich zu einem neuen Blick bewegen würde |
| **PIVOT** | Überfüllt oder beherrscht, aber ein Segment ist nachweislich unversorgt | Den nächsten Test machen, dann die engere Idee prüfen |
| **CROWDED** | Genug aktive Konkurrenten mit echten Kunden. Käufer zahlen schon dafür, es gibt also einen Markt, aber es wurde kein unversorgtes Segment gefunden | Nicht tot. Zuerst die Probleme und Ansätze ansehen: Jeder Ansatz bekommt sein eigenes Urteil. Dann den nächsten Test machen, um zu sehen, ob dein Vorsprung oder Ansatz echt ist. Nur bauen, wenn er besteht |
| **UNKNOWN** | Etwas, das das Urteil entscheidet, ist online nicht zu finden, und du hast es noch nicht gesagt. Das ist kein Bestehen | Beantworte die Fragen, die es dir stellt. Recherche, die es selbst machen kann, landet nie hier |
| **SURVIVES** | Volle Suchabdeckung, und nichts hat die Idee gekillt | Tiefere Validierung und Gespräche mit Käufern. Es ist kein „Go“ |
| **INCOMPLETE** | Die Beleg-Dateien fehlen oder sind fehlerhaft | Der Agent korrigiert sie und berechnet das Urteil erneut |

Drei echte Durchläufe mit allen Dateien, die der Agent geschrieben hat, findest du unter [examples](../../examples/README.md): alle drei CROWDED, jeder mit den Problemen, die seine Kunden noch haben, und zwei Ansätzen, die als eigene Ideen geprüft wurden.

### Kill-Flags

| Hartes Flag | Bestätigt, wenn |
|---|---|
| `platform_native` (killt) | Eine Plattform, für die der Käufer schon zahlt, liefert das als allgemein verfügbare Funktion. Eine offizielle Seite reicht |
| `saturated` (ergibt CROWDED, killt nie) | 5 oder mehr aktive direkte Konkurrenten verkaufen an denselben Käufer, und mindestens einer zeigt echte Verbreitung. Wird vom Skript berechnet |
| `dominant_incumbent` (killt) | Ein Anbieter beherrscht diese Aufgabe für diesen Käufer eindeutig. Braucht 2 Quellen auf verschiedenen Domains |
| `done_for_you_labour` (killt) | Der Umsatz wächst mit den Stunden des Gründers, nicht mit Software |
| `regulatory_blocker` (killt) | Es braucht eine Lizenz oder es droht ein Verbot, an dem der Gründer realistisch nicht vorbeikommt |

Weiche Flags erscheinen auf dem Leaderboard als Warnungen, killen aber nie: `tarpit`, `precedent_failure`, `platform_dependency`, `ai_commodity` und `unreachable_buyer`.

Du kannst die Schwellenwerte für jeden Workspace ändern. Siehe [Konfiguration](../../docs/USAGE.md#configuration).

## Regionen

Eine globale Basis läuft immer. Regionspakete ergänzen lokale Sprachen, Suchformulierungen, Plattformen, Marktplätze, Ausschreibungsportale, Jobbörsen und Finanzierungsquellen.

| Paket | Abdeckung | Sprachen |
|---|---|---|
| `global` | Immer aktiv | en |
| `us` | Vereinigte Staaten | en |
| `uk-eu` | Großbritannien, Deutschland, Frankreich, Spanien, Italien, Niederlande, Irland, Schweden, Polen | en, de, fr, es |
| `mena` | Golfstaaten (GCC), Ägypten, Jordanien | en, ar |
| `latam` | Brasilien, Mexiko, Argentinien, Kolumbien, Chile, Peru | pt, es, en |
| `india` | Indien | en, hi, hi-latn |
| `sea` | Indonesien, Philippinen, Vietnam, Thailand, Malaysia | en, id, vi, th, ms, tl |
| `africa` | Nigeria, Kenia, Südafrika | en, sw |

Du brauchst eine andere Region? Frag einfach, zum Beispiel „prüf das in Japan“ oder `--regions jp`. Der Agent folgt `references/regions/discovery.md` und entwirft in deinem Workspace ein Paket für diese Region. Du kannst den Entwurf prüfen und wiederverwenden. Gute Pakete sind als Pull Requests willkommen.

## Was du bekommst

Jede Idee bekommt einen eigenen Ordner in deinem Workspace:

```text
ideas-lab/
├── config.json              deine Regionen, Zeitzone, Schwellenwerte, Gründerprofil
├── LEADERBOARD.md           alle Ideen, gerankt
├── regions/                 Regionspakete, die der Agent für dich entworfen hat
└── ideas/invoice-chasing-for-uk-freelancers/
    ├── idea.md              die Idee, Annahmen, Status
    ├── searches.csv         jede Suche und jeder Abruf, mit Status
    ├── evidence.csv         jeder Konkurrent, Preis und jedes Signal, mit URL und Datum
    ├── check.json           Flags, Einstiegsnische, Premortem, Gegenrede
    └── verdict.json         das berechnete Urteil
```

Außerdem bekommst du einen kurzen Bericht im Chat. Er nennt das Urteil und die drei stärksten Belege, also benannte Konkurrenten mit Links und Preisen. Er nennt die Einstiegsnische oder sagt, warum es keine gibt. Und er sagt, was das Urteil ändern würde.

## Auch nützlich für

Das Urteil ist für eine einzige Frage gebaut: Ist diese Idee deine Zeit wert? Die Recherche dahinter ist aber ein Marktscan mit Quellen. Sie läuft in lokalen Sprachen, und jeder Konkurrent wird mit Link, Preis und Anzeichen von Verbreitung erfasst. Damit taugt sie für mehr als nur neue Ideen:

| Einsatz | Frag deinen Agenten | Was du lesen solltest |
|---|---|---|
| **Konkurrenzkarte** für ein Produkt, das du schon betreibst | `kill-or-build: <your product> for <buyer> in <region>` | `evidence.csv`: jeder Konkurrent mit URL, Preis und Verbreitung. Das Urteil ignorieren |
| **Eintritt in ein neues Land** | `... same product, check Germany and France` | Konkurrenten pro Region, und ob eine lokale Plattform die Aufgabe schon abdeckt |
| **Bevor du ein Feature baust** | `kill-or-build: <feature> as a product for <buyer>` | Das Flag `platform_native`: Ist es schon in eine Plattform eingebaut, die deine Käufer nutzen? |
| **Preisrecherche** | Die Prüfung ganz normal laufen lassen | Die Spalte `price` über alle Konkurrenten |
| **Die Idee von jemand anderem prüfen** (ein Pitch, ein Kundenbriefing, ein Hackathon-Beitrag) | Wie bei deiner eigenen Idee | Das Urteil, die Belege und die Gegenrede |
| **Einen Markt über längere Zeit beobachten** | `re-check <idea>`, sobald sie als veraltet markiert ist | Frische Belege und neues Urteil. Bewahre eine Kopie der alten `evidence.csv` zum Vergleich auf |

Es misst weder Nachfrage noch Marktgröße noch Zahlungsbereitschaft. Siehe [Grenzen](#limits).

## Voraussetzungen

- Ein Agent mit einem Websuche-Tool. Ein Tool zum Abrufen von Seiten oder ein Browser hilft, ist aber optional.
- Python 3.8 oder neuer, bzw. 3.9+, wenn du eine `timezone` setzt. Es nutzt nur die Standardbibliothek: keine pip-Installationen und keine API-Keys.
- Node.js, nur wenn du mit `npx skills` installierst.

Eine vollständige Prüfung einer Idee braucht meist 40 bis 70 Suchen. Wie lange das dauert, hängt von deinem Agenten ab und davon, wie viele Regionen du wählst.

## Datenschutz

Der Skill-Ordner enthält nur Anweisungen. Deine Ideen, Belege und dein Leaderboard liegen in einem Workspace-Ordner deiner Wahl (Standard `./ideas-lab`), nie im Skill selbst. Die `.gitignore` des Repos blockiert Workspace-Dateien, damit du deine Ideen nicht aus Versehen veröffentlichst. Während einer Prüfung ist der Agent angewiesen, sich nirgends zu registrieren, sich nirgends einzuloggen, niemanden zu kontaktieren und kein Geld auszugeben.

<a id="limits"></a>
## Grenzen

- Es ist nur so gut wie das Suchtool deines Agenten. Schwache Suche führt zu mehr UNKNOWN-Urteilen, und das ist das ehrliche Ergebnis.
- Es prüft, ob der Markt dir noch Platz lässt. Es beweist keine Nachfrage, schätzt keine Marktgröße und testet keine Zahlungsbereitschaft. SURVIVES heißt „lohnt sich zu validieren“, nicht „bau es“.
- Herstellerangaben werden als Angaben erfasst. Eine Feature-Seite beweist, dass ein Produkt existiert, nicht dass es funktioniert.

## Aufbau des Repos

```text
skills/kill-or-build/
  SKILL.md                  das Verfahren, dem der Agent folgt
  scripts/kob.py            init / new / log / edit / verdict / board (nur Standardbibliothek)
  templates/                idea.md, check.json, report.md
  references/
    kill-check.md           Suchebenen, Flag-Definitionen, Regeln für die Einstiegsnische
    evidence-rules.md       was als Beleg zählt und wie man ihn erfasst
    regions/                global, us, uk-eu, mena, latam, india, sea, africa, _template, discovery
tests/test_kob.py           Tests der Urteilslogik
examples/                   drei echte Durchläufe mit allen Dateien
docs/INSTALL.md             Installationsanleitung für jeden Agenten
docs/USAGE.md               Nutzungsanleitung
.claude-plugin/             Claude-Code-Plugin und Marketplace
```

## Mitmachen

**Neu hier?** Lies [CONTRIBUTING.md](../../CONTRIBUTING.md) und such dir ein [good first issue](https://github.com/ahmedelakkad/kill-or-build/labels/good%20first%20issue) aus. Für Regionspakete und Übersetzungen brauchst du kein Python.

- **Regionspakete** sind der nützlichste Beitrag. Kopiere `references/regions/_template.md` und fülle es mit lokalen Quellen, die du selbst geprüft hast; jede URL muss laden. Markiere Quellen, die einen Login brauchen oder einfache Abrufe blockieren, als `browser only`. Dann öffne einen PR.
- **Änderungen an der Urteilslogik** brauchen einen Test in `tests/test_kob.py`. Führe die Suite im Root des Repos mit `python3 -m unittest discover -s tests` aus.
- **Übersetzungen:** Die englische README ist die Quelle. Übersetzungen liegen in `docs/readme/` und können hinterherhinken. Korrekturen und neue Sprachen sind willkommen. Lass Befehle, Codeblöcke und Links unverändert, denn `tests/test_readme_translations.py` prüft sie.
- **Fehlerberichte** helfen am meisten, wenn sie den Ordner der Idee enthalten (`searches.csv`, `evidence.csv`, `check.json`, `verdict.json`). Entferne vorher alles Private.

## Status

**v0.7.0** ([Changelog](../../CHANGELOG.md)) macht die Marktprüfung in den Sprachen der Käufer, das Urteil und das Leaderboard. Jedes Urteil listet die gezählten Konkurrenten mit Link, Preis und Nutzung. Ein überfüllter Markt ist CROWDED, nicht KILL. Jetzt gräbt es nach dem, worüber sich die Kunden der Konkurrenz noch beschweren, macht aus diesen Problemen Ansätze und prüft die besten zwei als eigene Ideen, dazu kommen ein nächster Test und ein optionaler, belegter Gründervorteil. Es fragt für jede Idee, was du mitbringst, auch ob du die Käufer schon erreichst, und markiert jeden nächsten Test, der das voraussetzt. SURVIVES muss man sich verdienen: Konkurrenten, die die Kernaufgabe erledigen, zählen, auch wenn ihnen dein Extra fehlt, und globale Tools zählen, wenn deine Käufer sie nutzen können. Acht Regionspakete: global, USA, Großbritannien und EU, MENA, Lateinamerika, Indien, Südostasien und Afrika. Installation per `npx skills`, als Claude-Code-Plugin oder als Gemini-CLI-Erweiterung. Als Nächstes: eine Phase zur tieferen Validierung mit Nachfragebelegen und Zahlungsbereitschaft. Danach eine Testphase in der echten Welt, mit Erfolgskriterien, die vor dem Test feststehen.

## Danksagung

kill-or-build baut auf Ideen aus diesen Open-Source-Ideen-Validatoren und Gründer-Skills auf. Wir haben untersucht, wie sie funktionieren, und die Ideen in eigenen Worten neu geschrieben. Es wurde weder Text noch Code kopiert. Danke an ihre Autoren.

| Projekt | Was wir übernommen haben | Lizenz |
|---|---|---|
| [alinaqi/ideavalidator](https://github.com/alinaqi/ideavalidator) | Benannte Kill-Flags, die ein Skript prüft, mit der Rangfolge KILL > UNKNOWN > PIVOT; ein Kill braucht mehr als eine Quelle; die Idee so bewerten, wie sie formuliert ist, und größere Ideen als angrenzende Chancen parken; ein Auslöser für eine erneute Prüfung bei jedem Kill | MIT |
| [Latifox/find-me-saas](https://github.com/Latifox/find-me-saas) | Eine schnelle Prüfung kann eine Idee ausschließen, aber nie bestätigen; ein Ordner pro Idee mit `pivot_of`-Links; ein Skript, das die Ergebnisse aus den Dateien neu berechnet | MIT |
| [MaxKmet/idea-validation-agents](https://github.com/MaxKmet/idea-validation-agents) | Das ursprüngliche Projekt, auf dem find-me-saas aufbaut | MIT |
| [ferdinandobons/startup-skill](https://github.com/ferdinandobons/startup-skill) | Vorab-Prüfungen auf eine dominante Lösung, ein gescheitertes Vorbild und Regulierung; mindestens 3-mal umformulieren, bevor man etwas eine Lücke nennt; Labels `[Estimate]` und `[Assumption]` an Zahlen | MIT |
| [bucabay/saas-idea-hunt](https://github.com/bucabay/saas-idea-hunt) | Erfassen, was Leute getan haben, nicht was sie gesagt haben; ein Belegregister mit URL, Datum und kurzem Zitat für jede Zeile | MIT |
| [datou202307-design/trend-opportunity-radar](https://github.com/datou202307-design/trend-opportunity-radar) | Eine gescheiterte Suche ist kein leerer Markt; Abdeckung kommt vor Gewissheit | MIT |
| [EmanuelVogt/skills](https://github.com/EmanuelVogt/skills) | Aus grill-my-idea: die Regel für überfüllte Märkte, die Tarpit-Liste, Suchvorlagen in Landessprache und der Umgang mit Pitches und abgerufenen Seiten als nicht vertrauenswürdige Daten | MIT |
| [AndyShaman/premortem](https://github.com/AndyShaman/premortem) | Das umgekehrte Premortem, das vor falschen Kills schützt | MIT |
| [tomburgerch/tomahawkvc-startup-toolkit](https://github.com/tomburgerch/tomahawkvc-startup-toolkit) | Die Idee angreifen, bevor man sie beurteilt; eine verpflichtende Gegenrede | MIT |
| [emotixco/claude-skills-founder](https://github.com/emotixco/claude-skills-founder) | „Nicht gefunden“ schlägt eine Vermutung; Flags bei veralteten Daten; einen Skill mit Evals testen | MIT |
| [submato/startup-failure-diagnosis-skill](https://github.com/submato/startup-failure-diagnosis-skill) | Die Fragen zu Plattform-Bundles und KI als Massenware (nur Konzepte, keine Dateien übernommen) | Apache-2.0 |
| [nmsavaliya/claude-startup-validator](https://github.com/nmsavaliya/claude-startup-validator) | Konkurrenzklassen: direkt, indirekt, angrenzend und DIY | MIT |
| [wolulabs/hermes-founder-os](https://github.com/wolulabs/hermes-founder-os) | Die Liste schwacher Differenzierung („günstiger“, „nutzt KI“, „All-in-one“ sind keine Einstiegsnischen) | MIT |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | Vorsicht bei dünnen Suchergebnissen: Angaben, die nur aus Snippets stammen, markieren und jede Firma nur einmal zählen | MIT |

Dieselbe Liste mit Lizenzhinweisen steht in [NOTICE.md](../../NOTICE.md).

## Lizenz

MIT. Siehe [LICENSE](../../LICENSE).
