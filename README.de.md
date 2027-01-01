# Automation Monitor

<p align="center">
  <img src="custom_components/automation_monitor/brand/icon.png" width="96" alt="Automation Monitor Logo">
</p>

[![hacs_badge](https://img.shields.io/badge/HACS-Default-41BDF5.svg)](https://github.com/hacs/integration)
[![GitHub release](https://img.shields.io/github/v/release/olli-dot-dev/ha-automation-monitor)](https://github.com/olli-dot-dev/ha-automation-monitor/releases)
![Maintenance](https://img.shields.io/maintenance/yes/2027.svg)

[English](README.md) | **Deutsch** | [Français](README.fr.md) | [Español](README.es.md) | [Euskara](README.eu.md)

Eine schlanke Custom-Integration für Home Assistant (HACS) mit zwei
strukturierten Sensoren: Der eine erkennt fehlgeschlagene
Automationsläufe anhand der Trace-Daten, der andere meldet vorausschauend
Entitäten, die von deinen Automationen/Skripten/Szenen verwendet werden
und dauerhaft `unavailable` sind - ein Fehlerbild, das der Trace-basierte
Sensor überhaupt nicht sehen kann (siehe Erkennung nicht verfügbarer
verknüpfter Entitäten). Dazu optionale Reparatur-Meldungen, pro Sensor
einzeln schaltbar (siehe Reparatur-Meldungen), Logbuch-/Aktivitätseinträge
für beide, standardmäßig an (siehe Logbuch), und eine fertige
Dashboard-Karte mit einstellbaren Feldern und Filtern (siehe
Dashboard-Karte) - darüber hinaus keine Datenhaltung. Im Mittelpunkt
stehen Erkennung und strukturierte Bereitstellung der Daten; du kannst sie
genauso gut selbst anzeigen oder darauf reagieren (eine Markdown-Karte mit
den Markdown-Vorlagen weiter unten, `auto-entities`, eigene Automationen,
...).

<img src="assets/card-overview.png" width="460" alt="Dashboard-Karte mit fehlgeschlagenen Automationen und nicht verfügbaren verknüpften Entitäten">

Versionshinweise stehen in [CHANGELOG.md](CHANGELOG.md) (Englisch).

Ergänzt [Watchman](https://github.com/dummylabs/thewatchman), das deine
Konfiguration *statisch* auf fehlende Entitäten/Dienste prüft.
Automation Monitor deckt die andere Hälfte ab: Fehler *zur Laufzeit*,
wenn eine Automation tatsächlich läuft.

## Einfach erklärt

Bei einer Automation können zwei verschiedene Dinge schiefgehen, und
diese Integration achtet auf beide:

1. **„Sie ist gelaufen und dabei kaputtgegangen."** Deine Automation wurde
   tatsächlich ausgelöst, und darin ist etwas schiefgegangen (ein Licht
   hat nicht reagiert, ein Schritt hat einen Fehler geworfen). Wie beim
   Autostarten, wenn der Motor stottert.
   → überwacht von **`sensor.failed_automations`**.
2. **„Sie ist schon kaputt und wartet nur darauf."** Ein Licht, Schalter
   oder anderes Gerät, das deine Automation *verwendet*, ist offline -
   aber noch keine Automation hat versucht, es zu benutzen, also ist noch
   *nichts* fehlgeschlagen. Wie ein platter Reifen an einem geparkten
   Auto: jetzt schon kaputt, du bist nur noch nicht losgefahren.
   → überwacht von **`sensor.linked_entities_unavailable`**.

Jedes davon ist ein eigener Sensor, und beide laufen völlig unabhängig
voneinander - nutze einen allein oder beide zusammen:

| Sensor | Erkennt | Beispiel |
| --- | --- | --- |
| `sensor.failed_automations` | Eine Automation ist gelaufen und dabei ist ein Fehler aufgetreten | Ein Skriptschritt ruft einen Dienst auf, der fehlschlägt |
| `sensor.linked_entities_unavailable` | Ein Gerät, das eine Automation *verwenden würde*, ist offline, egal ob die Automation schon gelaufen ist | Ein Zigbee-Licht fällt aus dem Netz |

Beide liefern Daten (einen Sensor mit einer Liste), keine Reparatur.
Diese Integration ändert nie etwas in deinem Zuhause - sie beobachtet und
meldet nur. Was du mit der Meldung machst (Benachrichtigung, Dashboard,
eine Folge-Automation), liegt ganz bei dir.

**Was sie nicht kann:** Einen Fehler abfangen, *bevor* du speicherst
(ein vertippter Gerätename, eine Einstellung, die es nicht gibt) - das
ist eine Konfigurationsprüfung, und das erledigen HAs eigene
Einstellungen → System → Reparaturen (oder das separate Watchman) schon
gut. Diese Integration meldet sich erst, wenn wirklich etwas
schiefgegangen ist oder bereits kaputt herumliegt.

## Warum nicht einfach Watchman / die eingebauten Reparaturen von HA?

Beide prüfen auf Probleme, *bevor* du darauf stößt, aber nur auf
**statische** Konfigurationsfehler (ein vertippter Dienstname, eine
fehlende Entität) - dieselbe Kategorie, die
[Watchman](https://github.com/dummylabs/thewatchman) abdeckt. Automation
Monitor ist für die andere Hälfte da: Probleme, die erst **zur Laufzeit**
auftreten, bei völlig gültiger Konfiguration - ein Template, das je nach
aktuellem Zustand auf `None` läuft, ein bewusstes `stop: ... error: true`,
eine Cloud-Integration, die wegen ihres eigenen Backends ausfällt. Den
vollständigen Vergleich, auch wie sich die optionalen Reparatur-Meldungen
dieser Integration (siehe Reparatur-Meldungen unten) von HAs statischen
unterscheiden, findest du in
[TECHNICAL.md](TECHNICAL.md#why-not-just-use-watchman--has-built-in-repairs)
(Englisch).

## Voraussetzungen

- Home Assistant 2024.1 oder neuer
- Für die Installation über den Marketplace: Home Assistant 2026.11 oder
  neuer (eingebaut), oder [HACS](https://hacs.xyz/) bei älteren Versionen;
  für eine manuelle Installation nicht nötig

## Installation

### Marketplace (Home Assistant 2026.11 und neuer)

Seit 2026.11 ist HACS als **Marketplace** in Home Assistant eingebaut.

[![Öffne deine Home-Assistant-Instanz und ein Repository im Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=olli-dot-dev&repository=ha-automation-monitor&category=integration)

Automation Monitor ist im Marketplace gelistet, ein eigenes Repository
ist nicht nötig. Klick auf das Badge oben oder such von Hand:

1. Öffne **Einstellungen → Marketplace**
2. Suche nach **Automation Monitor**
3. Öffne den Eintrag und klicke auf **Installieren**

Wenn Home Assistant unter **Einstellungen → System → Reparaturen** nach
einem Neustart fragt, starte einmal neu.

Bei Home Assistant vor 2026.11 mit HACS: **HACS** öffnen, nach
**Automation Monitor** suchen, herunterladen, neu starten.

### Manuell

1. Kopiere den Ordner `custom_components/automation_monitor` in das Verzeichnis `config/custom_components/` deiner HA-Installation
2. Starte Home Assistant neu

## Einrichtung

Nach Installation und Neustart:

1. Öffne **Einstellungen → Geräte & Dienste → + Integration hinzufügen**
2. Suche nach **Automation Monitor** und klicke darauf
3. Bestätigen - zum Aktivieren ist keine Konfiguration nötig

`sensor.failed_automations` und `sensor.linked_entities_unavailable`
erscheinen sofort. Um später etwas zu ändern, öffne den Eintrag der
Integration und klicke auf **Konfigurieren** (siehe Konfiguration).

## Dashboard-Karte

Die Integration bringt ihre eigene Dashboard-Karte mit und lädt sie
automatisch - kein separater Download, keine manuelle
Dashboard-Ressource. Nach Installation oder Update den Browser einmal neu
laden (die Karte hat dieselbe Version wie die Integration).

Hinzufügen über **Dashboard bearbeiten → Karte hinzufügen → Automation
Monitor**, oder in YAML:

```yaml
type: custom:automation-monitor-card
```

Das zeigt beide Listen (fehlgeschlagene Automationen, nicht verfügbare
verknüpfte Entitäten), ein Zähler-Badge pro Sensor im Kopf, die
pausierten Labels (siehe Bedingte Überwachung) und eine kurze
„Alles in Ordnung"-Meldung, wenn nichts zu melden ist. Ein Tippen auf
einen Eintrag öffnet den Automations-Editor (fehlgeschlagene Automation)
bzw. die Geräteseite (nicht verfügbare Entität).

Alles lässt sich im visuellen Editor oder in YAML einstellen:

<img src="assets/card-editor.png" width="420" alt="Visueller Karteneditor mit aufgeklapptem Filter-Bereich">

Alle Optionen sind optional:

| Option | Standard | Beschreibung |
| --- | --- | --- |
| `title` | `Automation Monitor` | Kartentitel; `""` blendet ihn aus |
| `sections` | `[failed, linked]` | Welche Listen angezeigt werden, in dieser Reihenfolge |
| `failed_fields` | `[last_error_time, error_message]` | Zeilen pro fehlgeschlagener Automation unter ihrem Namen: beliebige aus `entity_id`, `error_step`, `last_error_time`, `error_message`, `consecutive_failures` |
| `linked_fields` | `[unavailable_since, referenced_by]` | Zeilen pro nicht verfügbarer Entität: beliebige aus `entity_id`, `state`, `unavailable_since`, `referenced_by` |
| `sort` | `newest` | `newest` (neueste zuerst), `oldest` (älteste zuerst) oder `name` |
| `time_format` | `relative` | `relative` („vor 5 Minuten") oder `absolute` |
| `max_items` | `0` | Max. Einträge pro Liste, `0` = alle |
| `tap_action` | `default` | `default` (Editor/Geräteseite), `more_info` oder `none` |
| `show_search` | `false` | Suchfeld in der Karte, filtert beim Tippen |
| `show_paused_labels` | `true` | Pausierte bedingte Labels anzeigen |
| `show_reset_button` | `false` | Zurücksetzen-Button pro fehlgeschlagener Automation (ruft `automation_monitor.reset` auf) |
| `hide_if_empty` | `false` | Ganze Karte ausblenden, wenn nichts zu melden ist |
| `empty_message` | - | Eigener Text statt der „Alles in Ordnung"-Meldung |
| `failed_entity` / `linked_entity` | `sensor.failed_automations` / `sensor.linked_entities_unavailable` | Nur nötig, wenn du die Sensoren umbenannt hast |

**Filter** - alle mit UND verknüpft; Entitätsmuster sind entity_ids mit
`*` als Platzhalter, als Liste oder kommagetrennt:

| Option | Gilt für | Beschreibung |
| --- | --- | --- |
| `include_entities` | beide | Nur diese Entitäten (die Automation bzw. die nicht verfügbare Entität) |
| `exclude_entities` | beide | Diese Entitäten ausblenden |
| `labels` | beide | Nur Einträge mit mindestens einem dieser Labels (Label-IDs; Entität oder ihr Gerät) |
| `exclude_labels` | beide | Einträge mit einem dieser Labels ausblenden |
| `search` | beide | Fester Textfilter auf Name, entity_id und Fehlertext / verwendende Automationen |
| `error_contains` | fehlgeschlagen | Nur Fehler, deren Fehlermeldung einen dieser Texte enthält |
| `min_consecutive_failures` | fehlgeschlagen | Nur Fehler mit mindestens so vielen Fehlschlägen in Folge |
| `min_unavailable_minutes` | verknüpft | Nur Entitäten, die mindestens so lange nicht verfügbar sind |
| `referenced_by` | verknüpft | Nur Entitäten, die von passenden Automationen/Skripten/Szenen verwendet werden |

Eine Karte mit nur einer Liste, gefiltert auf passende Automationen, mit
allen Feldern, absoluten Zeiten und Suchfeld:

<img src="assets/card-filtered.png" width="460" alt="Gefilterte Karte mit einer fehlgeschlagenen Automation, allen Feldern und Suchfeld">

Beispiel - eine Karte pro Bereich des Hauses, nur was schon eine Weile
kaputt ist, ausgeblendet wenn alles in Ordnung ist:

```yaml
type: custom:automation-monitor-card
title: Garten
include_entities: automation.garten_*, switch.garten_*
min_unavailable_minutes: 60
failed_fields: [error_step, last_error_time, error_message]
show_reset_button: true
hide_if_empty: true
```

Die Texte der Karte gibt es auf Englisch und Deutsch, passend zur
Sprache deines Profils.

## Verwendung

Beide Sensoren arbeiten nach der Installation passiv - im Alltag musst
du nichts manuell auslösen:

- **`sensor.failed_automations`** enthält die aktuell fehlschlagenden
  Automationen in seinem Attribut `automations`; siehe Dashboard-Karte
  oben bzw. Empfohlene Benachrichtigungs-Automation / Markdown-Vorlagen
  unten für fertige Wege, sie im Dashboard oder als Benachrichtigung
  anzuzeigen
- **Eine zusammengefasste Automation mit mehreren unabhängigen Triggern**
  (z. B. eine Automation, die per `choose:` getrennt auf Anwesenheit,
  eine Fernbedienung und den Sonnenstand reagiert) kann gleichzeitig
  mehrmals in `automations` auftauchen - ein Eintrag pro aktuell
  fehlschlagendem Trigger, nicht einer pro Automation. Ein erfolgreicher
  Lauf über einen *anderen* Trigger löscht den noch erfassten Fehler
  eines anderen Triggers nicht mehr, nur weil beide dieselbe
  entity_id haben
- **`sensor.linked_entities_unavailable`** enthält in seinem Attribut
  `entities` die Entitäten, die von deinen Automationen/Skripten/Szenen
  verwendet werden und länger als der eingestellte Schwellwert nicht
  erreichbar sind
- Mit **bedingter Überwachung** listen beide Sensoren außerdem die gerade
  pausierten Labels in ihrem Attribut `paused_labels` (siehe
  Konfiguration → Bedingte Überwachung)
- Rufe `automation_monitor.reset` auf, um einen hängenden Fehlereintrag
  (oder mehrere) zu löschen, ohne auf einen Neustart oder einen
  erfolgreichen neuen Lauf zu warten (siehe Aktionen)
- Rufe `automation_monitor.rebuild_linked_entities` direkt nach dem
  Bearbeiten eines Skripts auf, damit die Änderung sofort übernommen wird
  statt erst beim periodischen Sicherheits-Neuaufbau (siehe Aktionen)
- **Ein Neustart von Home Assistant setzt beide Sensoren zurück** - keine
  Speicherung über Neustarts hinweg, mit Absicht.
  `sensor.failed_automations` startet leer (reagiert nur auf neue
  Auslösungen, nicht auf das, was vorher schon kaputt war). Bei
  `sensor.linked_entities_unavailable` muss ein Gerät, das schon seit
  Tagen kaputt ist, nach einem Neustart meist *erneut* den vollen
  Schwellwert abwarten, da die meisten Entitäten beim Start von HA einen
  frischen Zeitstempel von ihrer Integration bekommen.

## Fehlerklassifizierung

Nur echte Laufzeitfehler zählen als „fehlgeschlagen" - ausgewertet wird
das `script_execution`-Ergebnis aus HAs Trace, kein Abgleich von
Log-Texten. Eine nicht erfüllte `condition:`-Aktion mitten im Ablauf ist
*kein* Fehler (gewolltes Verhalten); ein `stop: ... error: true`, eine
nicht abgefangene Exception oder ein Schritt, der mit
`continue_on_error: true` einen echten Fehler verschluckt hat, dagegen
schon. Die vollständige Tabelle der `script_execution`-Werte und die
Begründung zu jedem findest du in
[TECHNICAL.md](TECHNICAL.md#failure-classification) (Englisch) - auch
warum das nur mit Live-Tests richtig hinzubekommen war, denn ein erster
Versuch, „gewollter Stopp" und „echter Abbruch" allein anhand der
Trace-Daten zu unterscheiden, erwies sich als falsch.

Wird ein Lauf als Fehler eingestuft, heißt das nicht zwingend, dass er
sofort gemeldet wird: Eine zweite, unabhängige Einstellung - der
Schwellwert für Fehler in Folge (Standard 1, also Meldung schon beim
ersten Fehler) - legt fest, wie viele *aufeinanderfolgende* Fehler eine
Automation braucht, bevor `sensor.failed_automations` sie tatsächlich
meldet, mit optionaler Ausnahme pro Entität für besonders unzuverlässige
Geräte. Siehe Konfiguration.

Ein dritter, separater Mechanismus: **ignorierte Fehlertexte**
(Allgemeine Einstellungen) - eine Liste von Textbausteinen, die gegen die
Fehlermeldung geprüft werden. Passt einer davon, wird der Lauf behandelt,
als hätte er nie stattgefunden (keine Änderung am Zähler, keine Meldung),
obwohl es ein echter Fehler ist. Nützlich für einen bestimmten,
bekannten sporadischen Fehler (z. B. ein vorübergehender
Verbindungsfehler eines bestimmten Geräts), den du stummschalten willst,
ohne alle *anderen* Fehlerarten dieser Automation aus dem Blick zu
verlieren - anders als beim Ausschließen der ganzen Automation (siehe
Konfiguration → Automationen) oder einer ganzen Entität bzw. eines Geräts
(siehe Konfiguration → Entitäten).

Verwendet HAs Trace-API statt Log-Meldungen zu parsen (fehleranfällig -
Freitext, sprachabhängig, ändert sich zwischen HA-Versionen) - wie das
umgesetzt ist und was du zuerst prüfen solltest, falls es mit einer
künftigen HA-Version nicht mehr funktioniert, steht in
[TECHNICAL.md](TECHNICAL.md#data-source) (Englisch).

## Erkennung nicht verfügbarer verknüpfter Entitäten

Ein zweiter, unabhängiger Sensor für ein Fehlerbild, das der
Trace-basierte Sensor oben überhaupt nicht sehen kann: Ein Dienstaufruf
an eine Entität, die gerade `unavailable` ist (z. B. ein nicht
reagierendes Zigbee-/WLAN-Gerät), wird von HAs Dienst-Verteilung
stillschweigend übersprungen - ohne Trace-Fehler, Log-Warnung oder
sonstiges Signal. Dieser Sensor geht deshalb vorausschauend vor, statt
darauf zu warten, dass eine Automation läuft und fehlschlägt: Er sucht
alle Entitäten, die von deinen Automationen, Skripten und Szenen
verwendet werden, beobachtet ihren Zustand und meldet alle, die länger
als ein einstellbarer Schwellwert (Standard 15 Minuten) durchgehend
`unavailable` sind (**nicht** `unknown` - das ist oft legitim, z. B. direkt
nach einem Neustart).

Wie genau Entitäten aufgelöst werden (auch über Geräte-/Bereichsziele),
wie die Zuordnung aktuell bleibt und die Begründung hinter jeder der
Konfigurationsoptionen unten steht in
[TECHNICAL.md](TECHNICAL.md#linked-entity-unavailability-detection-mechanism)
(Englisch).

## Konfiguration

Klicke im Eintrag der Integration (Einstellungen → Geräte & Dienste →
Automation Monitor) auf **Konfigurieren**. Es öffnet sich ein Menü mit
vier Einträgen (Allgemeine Einstellungen, Entitäten, Automationen,
Bedingte Überwachung):

![Optionsmenü: Allgemeine Einstellungen, Entitäten, Automationen](assets/options-menu.png)

### Allgemeine Einstellungen

Einstellungen, die nicht eindeutig entitäts- oder automationsbezogen
sind: der Schwellwert für `linked_entities_unavailable` (siehe Erkennung
nicht verfügbarer verknüpfter Entitäten), ausgeschlossene Labels (wirken
auf *beide* Sensoren gleichzeitig - wie sich das von den entitäts-/
automationsbezogenen Einstellungen unterscheidet, steht unten), ob pro
Sensor eine Reparatur-Meldung erstellt wird (siehe Reparatur-Meldungen),
der globale Schwellwert für Fehler in Folge und ignorierte Fehlertexte
(zu beiden siehe Fehlerklassifizierung).

![Allgemeine Einstellungen](assets/options-general.png)

### Entitäten

Einstellungen auf Entitätsebene - hier auswählen, Werte auf einem
zweiten Bildschirm eingeben, da HAs Auswahlfelder kein einzelnes Element
für „Entität + Zahl" haben:

![Entitäten-Einstellungen](assets/options-entities.png)

- **Ignorierte Entitäten** - wirkt nur auf
  `sensor.linked_entities_unavailable` (siehe Erkennung nicht verfügbarer
  verknüpfter Entitäten)
- **Entitäten mit eigenem Schwellwert für Fehler in Folge** - wirkt nur
  auf `sensor.failed_automations`: überschreibt den globalen Standard aus
  den Allgemeinen Einstellungen für Automationen, die diese bestimmte
  Entität verwenden - nützlich für ein einzelnes unzuverlässiges Gerät
  (z. B. einen Ausreißer im Zigbee-Netz), ohne den Schwellwert für alle
  Automationen anzuheben. Details zum Abgleich und was bei mehreren
  Ausnahmen passiert, stehen in
  [TECHNICAL.md](TECHNICAL.md#per-entity-streak-threshold-override)
  (Englisch).

### Automationen

Einstellungen auf Automationsebene, gleicher Ablauf wie bei Entitäten
oben (erst auswählen, dann Detailbildschirm):

![Automationen-Einstellungen](assets/options-automations.png)

- **Ausgeschaltete Automationen überspringen** - wirkt nur auf
  `sensor.linked_entities_unavailable` (siehe Erkennung nicht verfügbarer
  verknüpfter Entitäten)
- **Automationen mit eigenem Ausschluss pro Sensor** - hier Automationen
  auswählen, dann auf dem nächsten Bildschirm festlegen, von welchem
  Sensor (oder beiden) jede ausgeschlossen werden soll. Anders als ein
  ausgeschlossenes Label (Allgemeine Einstellungen, schließt immer von
  *beiden* Sensoren aus) kann eine Automation so von nur einem
  ausgeschlossen werden - z. B. eine bekannt unzuverlässige Automation
  aus `sensor.failed_automations`, während die von ihr verwendeten
  Entitäten weiter von `sensor.linked_entities_unavailable` überwacht
  werden (andere Automationen können dieselben Entitäten verwenden).

### Bedingte Überwachung

Labels, deren Automationen/Entitäten/Geräte nur überwacht werden,
**solange ein Sensor einen bestimmten Zustand hat** - hier die Labels
auswählen, dann auf dem nächsten Bildschirm für jedes den Sensor und
den/die Zustand/Zustände eintragen.

Typischer Fall: Beim Verlassen des Hauses werden mehrere smarte
Steckdosen ausgeschaltet. Jede Automation, die ein Gerät dahinter
verwendet (HomePods, ...), tauchte bisher als fehlgeschlagen auf, und
die Geräte selbst als nicht verfügbar, obwohl eigentlich nichts kaputt
war. Gib diesen Automationen (und/oder den Geräten) ein Label wie
„Anwesenheitsabhängig", verknüpfe es z. B. mit
`binary_sensor.home_occupied` = `on`, und sie werden einfach nicht
geprüft, solange niemand zu Hause ist.

Solange die Bedingung eines Labels **nicht** erfüllt ist, wird alles mit
diesem Label genau wie ein ausgeschlossenes Label behandelt (Allgemeine
Einstellungen), bei beiden Sensoren:

- **Automation mit dem Label**: Ihre Läufe werden nicht klassifiziert
  (`sensor.failed_automations`), und sie dient nicht als Quelle für
  `sensor.linked_entities_unavailable`. Bereits erfasste Fehler werden
  gelöscht, sobald die Bedingung nicht mehr erfüllt ist - z. B. ein
  Fehler, weil die Steckdose ein paar Sekunden ausging, bevor die
  Anwesenheit auf „abwesend" wechselte.
- **Entität oder Gerät mit dem Label**: wird nicht von
  `sensor.linked_entities_unavailable` überwacht.

Jedes Label hat seinen eigenen Sensor und Zustand/Zustände, verschiedene
Labels können also an verschiedene Sensoren gebunden sein, z. B.:

| Label | Sensor | Überwacht solange |
| --- | --- | --- |
| Anwesenheitsabhängig | `binary_sensor.home_occupied` | `on` |
| Büro | `binary_sensor.office_occupied` | `on` |
| Ferienhaus | `person.alex` | `home`, `holiday_home` |

Details:

- **Zustände** sind Rohzustände, nicht die angezeigten/übersetzten
  (`on`/`off`, `home`/`not_home`, ...). Mehrere sind möglich,
  kommagetrennt - die Bedingung ist erfüllt, wenn der Sensor in einem
  davon ist.
- **Mehrere bedingte Labels** an einem Objekt: Es wird nur überwacht,
  solange *alle* ihre Bedingungen erfüllt sind.
- **Sensor nicht verfügbar, unbekannt oder fehlt**: Die Überwachung
  bleibt aktiv (fail-open), damit ein defekter Anwesenheitssensor die
  Überwachung nicht unbemerkt dauerhaft abschalten kann.
- **Karenzzeit** (Standard 5 Minuten, 0 schaltet sie ab): Nachdem die
  Bedingung wieder erfüllt ist, ignoriert `sensor.failed_automations`
  Automationen mit dem Label noch so lange - Geräte, die durch dasselbe
  „nach Hause gekommen"-Ereignis wieder eingeschaltet werden, brauchen
  einen Moment zum Hochfahren, und Ankunfts-Automationen, die sie
  verwenden, würden genau in diesem Fenster fehlschlagen. Sie beginnt nur
  bei einem echten Wechsel von *nicht erfüllt* zu *erfüllt* - nicht, wenn
  der Sensor zwischen zwei erlaubten Zuständen wechselt (z. B. `home` →
  `holiday_home`), und nicht nach einem Neustart von Home Assistant.
  Für `sensor.linked_entities_unavailable` übernimmt der normale
  Schwellwert für Nichtverfügbarkeit dieselbe Aufgabe: Er zählt ab dem
  Moment, in dem die Überwachung wieder aufgenommen wurde, nicht ab dem
  letzten Zustandswechsel des (womöglich seit Stunden nicht verfügbaren)
  Geräts.
- Ein geändertes Label an einer Automation/Entität/einem Gerät wirkt beim
  nächsten Lauf (fehlgeschlagene Automationen) bzw. beim nächsten
  Neuaufbau der Zuordnung (verknüpfte Entitäten, siehe Aktionen) - wie bei
  ausgeschlossenen Labels.
- **Sehen, was pausiert ist**: Beide Sensoren haben ein Attribut
  `paused_labels` - die Namen der bedingten Labels, die gerade nicht
  überwacht werden (leere Liste, wenn alles geprüft wird). Bei
  `sensor.failed_automations` gehören auch Labels dazu, die noch in der
  Karenzzeit sind, und es aktualisiert sich von selbst, sobald die
  Karenzzeit endet. Praktisch, um „0 Fehler" von „0 Fehler, aber ein Teil
  des Hauses wird gerade nicht geprüft" zu unterscheiden, z. B. in einer
  Markdown-Karte:

  ```jinja
  {% set paused = state_attr('sensor.failed_automations', 'paused_labels') %}
  {% if paused %}Pausiert: {{ paused | join(', ') }}{% endif %}
  ```
- **Logbuch**: Ein Fehler oder eine nicht verfügbare Entität, die wegen
  pausierter Überwachung wegfällt, wird als „no longer monitored for now
  (conditional monitoring paused)" eingetragen, nicht als „recovered"/
  „became available again" - repariert wurde ja nichts (siehe Logbuch).

## Reparatur-Meldungen

Zwei unabhängige Schalter unter Allgemeine Einstellungen (siehe
Konfiguration), standardmäßig aus: einer für `sensor.failed_automations`,
einer für `sensor.linked_entities_unavailable`. Schalte einen, beide oder
keinen ein - sie beeinflussen sich nicht gegenseitig.

Erscheint unter **Einstellungen → System → Reparaturen** - nur für
Admins sichtbar, anders als die dauerhafte Benachrichtigung (Glocke), die
dadurch ersetzt wurde (diese HA-Komponente kennt überhaupt keine
Zielgruppe pro Nutzer/Admin - warum das wichtig genug war, um komplett
umzusteigen, steht in
[TECHNICAL.md](TECHNICAL.md#repairs-issues-internals), Englisch).

![Reparaturen-Übersicht: eine offene Meldung von Automation Monitor](assets/repairs-overview.png)

Eine Meldung pro aktuell fehlgeschlagener Automation / aktuell nicht
verfügbarer verknüpfter Entität - nicht eine Sammelkarte wie bei der
alten Benachrichtigung. Passt dazu, wie die Reparaturen-Seite mehrere
Meldungen ohnehin als einzelne, separat ausblendbare Zeilen zeigt:

- Wird erstellt, sobald eine Automation/Entität gemeldet wird, bei jedem
  weiteren Fehler an Ort und Stelle aktualisiert (neue Fehlermeldung/
  Zeitstempel - die issue_id bleibt gleich, es ist also dieselbe Zeile,
  keine neue, die sich ansammelt), und automatisch gelöscht, sobald sich
  das Problem erledigt: ein erfolgreicher Lauf, die Entität ist wieder
  verfügbar, oder die Aktion `reset` löscht den Eintrag (siehe Aktionen).
  Ebenfalls gelöscht, wenn die bedingte Überwachung die
  Automation/Entität pausiert (siehe Konfiguration → Bedingte
  Überwachung).
- Beim Öffnen einer Meldung siehst du alle Details, inklusive eines
  klickbaren Links direkt in den Automations-Editor (bzw. bei einer
  verknüpften Entität auf ihre Geräteseite) und, bei einer verknüpften
  Entität, welche Automationen/Skripte sie verwenden:

  ![Reparatur-Meldung im Detail, mit klickbarem Link in den Automations-Editor](assets/repairs-detail.png)

- Das Ausschalten eines Schalters löscht sofort alle offenen Meldungen
  dieses Sensors, auch wenn gerade welche offen waren.
- Das Speichern *irgendeiner* Option (auch einer unabhängigen wie dem
  Schwellwert) löscht **keine** bereits offenen Meldungen, die weiterhin
  zutreffen - jeder Abgleich betrifft nur Meldungen mit dem Präfix des
  eigenen Sensors und vergleicht mit dem, was der Sensor aktuell meldet,
  statt alles zu löschen und von vorn anzufangen.
- **„Ignorieren" bei einer Meldung** blendet sie in der Reparaturen-Liste
  aus, ohne etwas zu löschen, und - anders als man vielleicht erwartet -
  sie *bleibt* auch bei wiederholten Aktualisierungen desselben Problems
  ausgeblendet (neue Fehlermeldung/Zeitstempel bei jedem neuen Fehler).
  Sie erscheint erst wieder, wenn die Meldung tatsächlich gelöscht und
  später neu erstellt wird, d. h. die Automation/Entität muss sich
  mindestens einmal wirklich erholen, bevor sie erneut fehlschlägt. Wie
  das gegen HAs eigenen Quellcode geprüft wurde, steht in
  [TECHNICAL.md](TECHNICAL.md#what-ignorierenignore-on-an-issue-actually-does)
  (Englisch).

Der Schweregrad ist immer `warning` (nicht `critical`) - ein echtes
Problem, das einen Blick wert ist, aber nichts, was HA selbst lahmgelegt
hat. Nur Erkennung, wie bei den Sensoren: Es gibt keinen
Reparatur-Ablauf, die Meldung verweist nur auf dasselbe Problem, das der
Sensor schon erfasst - über den Editor-Link die Automation/das Gerät
reparieren, dann verschwindet die Meldung von selbst.

Gedacht ist das als schnelle, bei Bedarf immer aktive Admin-Ansicht,
nicht als Push-Nachricht aufs Handy - dafür siehe Empfohlene
Benachrichtigungs-Automation unten, die du parallel zu diesen Schaltern
nutzen kannst (sie stören sich nicht; das eine erstellt einen Eintrag
unter Reparaturen, das andere schickt eine einmalige Push-Nachricht pro
neuem Fehler).

## Logbuch

Beide Sensoren schreiben einen Eintrag auf HAs eingebaute Seite
**Einstellungen → Aktivität** (in älteren HA-Versionen **Logbuch** - der
Eintrag in der Seitenleiste wurde in einer neueren Frontend-Version in
„Aktivität" umbenannt; die Seite und URL dahinter heißen weiterhin
`logbook`), und zwar einmal pro echtem *Wechsel* zwischen gemeldet und
erledigt - nicht bei jeder wiederholten Aktualisierung einer bereits
offenen Meldung, damit es sich wie echter Verlauf liest und nicht wie
Rauschen:

- `sensor.failed_automations`: „**\<Name\>** failed: \<Fehlermeldung\>" /
  „**\<Name\>** recovered"
- `sensor.linked_entities_unavailable`: „**\<Name\>** became unavailable
  (referenced by an automation/script/scene)" / „**\<Name\>** became
  available again"

Fällt ein Eintrag nur weg, weil die bedingte Überwachung ihn pausiert
hat (siehe Konfiguration → Bedingte Überwachung), lautet der Eintrag
stattdessen „no longer monitored for now (conditional monitoring
paused)", und das zugehörige Ereignis
`automation_monitor_failure_resolved`/
`automation_monitor_linked_entity_available` enthält
`reason: monitoring_paused` (sonst `reason: resolved`) - so können deine
eigenen Automationen, die auf diese Ereignisse hören, beides
unterscheiden.

Standardmäßig an und unabhängig von den Schaltern für
Reparatur-Meldungen oben (Allgemeine Einstellungen) - du kannst also
Aktivitätsverlauf ohne Reparatur-Meldungen haben oder umgekehrt. Keine
Konfiguration nötig, wie bei HAs eigenen eingebauten
`automation_triggered`-Logbucheinträgen.

## Sprache

Bisher Englisch, Deutsch, Französisch, Spanisch und Baskisch
(`en`/`de`/`fr`/`es`/`eu`) - Deutsch kam als erstes dazu, auf Wunsch
eines deutschsprachigen Nutzers, dem die (damals nur englischen)
Benachrichtigungen schwer verständlich waren. Folgt automatisch der
Systemsprache von HA (Einstellungen → System → Allgemein → Sprache,
`hass.config.language`) - nichts zu konfigurieren. Für alle anderen
Sprachen wird Englisch verwendet.

Entitätsnamen, der Optionsdialog sowie Titel und Beschreibungen der
Reparatur-Meldungen laufen alle über HAs eigenes eingebautes
Übersetzungssystem - nichts Besonderes, obwohl der Text der
Reparatur-Meldungen zur Laufzeit aus Live-Daten erzeugt wird
(Fehlermeldung, Zeitstempel, Link) statt aus festem Formulartext. Wie
das funktioniert und warum es einen früheren selbstgebauten Ansatz
ersetzt hat, steht in [TECHNICAL.md](TECHNICAL.md#language-mechanism)
(Englisch). Die *Namen* von Entitäten/Automationen und die Fehlermeldungen
selbst werden nie übersetzt (das sind deine eigenen Daten bzw. der
Fehlertext einer anderen Integration).

Eine weitere Sprache hinzufügen: `translations/<lang>.json` als Kopie von
`translations/en.json` anlegen - deckt Entitätsnamen, Optionsdialog und
Text der Reparatur-Meldungen gemeinsam ab, kein separater Mechanismus
nötig.

## Aktionen

`automation_monitor.reset` löscht aktuell erfasste Fehler, ohne auf
einen Neustart oder einen erneuten Erfolg jeder Automation zu warten -
setzt außerdem den Zähler für Fehler in Folge (siehe Konfiguration /
Fehlerklassifizierung) auf null zurück, damit die Automation nicht beim
nächsten Fehler sofort wieder gemeldet wird:

- Ohne Ziel: löscht alle aktuell erfassten Fehler.
- `entity_id: automation.xyz`: löscht alle Einträge dieser Automation,
  falls vorhanden - eine zusammengefasste Automation mit mehreren
  unabhängigen Triggern (siehe Verwendung oben) kann mehrere gleichzeitig
  haben.

`automation_monitor.rebuild_linked_entities` baut die Zuordnung
Automation/Skript/Szene → verwendete Entität, die der Sensor für
verknüpfte Entitäten nutzt, sofort neu auf, statt auf den periodischen
Sicherheits-Neuaufbau alle 20 Minuten zu warten. Kein Ziel, keine
Felder - nützlich direkt nach dem Bearbeiten eines Skripts oder einer
Szene (warum gerade Skripte und Szenen das brauchen, steht unter
Erkennung nicht verfügbarer verknüpfter Entitäten).

## Aktualisieren

Über HACS installiert (empfohlen, siehe Installation)? HACS legt für
jedes verwaltete Repository eine eigene Update-Entität an, auch für
benutzerdefinierte Repositories - such nach einer Entität wie
`update.automation_monitor_update` (der genaue Name kann abweichen), die
die neue Version auch tatsächlich installieren kann, anders als eine
selbstgebaute GitHub-Abfrage-Entität, die dieses Projekt früher
mitbrachte (in v0.9.0 genau deshalb entfernt - siehe CHANGELOG). Du
kannst auch einfach in HACS selbst nachsehen.

Manuell installiert (ohne HACS)? Dann gibt es keinerlei automatische
Update-Erkennung - behalte die
[Releases-Seite](https://github.com/olli-dot-dev/ha-automation-monitor/releases)
oder [CHANGELOG.md](CHANGELOG.md) im Blick und wiederhole die Schritte
der manuellen Installation mit der neuen Version, wenn du aktualisieren
willst.

## Empfohlene Benachrichtigungs-Automation (nur Dokumentation, nicht Teil der Integration)

Du willst statt der (oder zusätzlich zu den) eingebauten
Reparatur-Meldungen aus dem Abschnitt Reparatur-Meldungen oben eine
Push-Nachricht aufs Handy? Dann nimm das hier - eine Reparatur-Meldung
ist nur für Admins sichtbar und liegt unter Einstellungen → System →
Reparaturen, sie kommt nicht als Push aufs Handy. Löst nur aus, wenn die
Anzahl der Fehler *steigt* (ein wirklich neuer Fehler), nicht bei jedem
Zustandsschreiben und nicht, wenn die Anzahl durch ein Zurücksetzen oder
einen erfolgreichen neuen Versuch sinkt. Vergleicht die Liste
`automations` mit ihrem vorherigen Wert, sodass die Benachrichtigung nur
die neu hinzugekommenen Einträge enthält, auch wenn mehrere Fehler im
selben Update ankommen.

```yaml
triggers:
  - trigger: state
    entity_id: sensor.failed_automations
condition: >
  {{ trigger.to_state.state | int(0) > trigger.from_state.state | int(0) }}
actions:
  - variables:
      previous_ids: >
        {{ trigger.from_state.attributes.automations
           | default([]) | map(attribute='entity_id') | list }}
      new_failures: >
        {{ trigger.to_state.attributes.automations
           | rejectattr('entity_id', 'in', previous_ids) | list }}
  - repeat:
      for_each: "{{ new_failures }}"
      sequence:
        - action: notify.notify  # durch dein Benachrichtigungsziel ersetzen, z. B. notify.mobile_app_dein_handy
          data:
            title: "Automation fehlgeschlagen: {{ repeat.item.name }}"
            message: >
              {{ repeat.item.error_message }}
              ({{ repeat.item.error_step }}, {{ repeat.item.last_error_time }})
mode: queued
```

Ersetze `notify.notify` durch ein konkretes Benachrichtigungsziel (z. B.
`notify.mobile_app_dein_handy`). `mode: queued`, damit kurz
nacheinander eintreffende Fehler jeweils ihre eigene Benachrichtigung
bekommen, statt sich gegenseitig abzubrechen.

## Markdown-Vorlagen (nur Dokumentation, nicht Teil der Integration)

Eine Alternative zur Dashboard-Karte oben: einfache Markdown-Karten mit
Templates, falls du die Anzeige lieber selbst bauen willst. Sie zeigen
dieselben Daten.

```yaml
type: markdown
content: >
  {% for a in state_attr('sensor.failed_automations', 'automations') %}
  **{{ a.name }}** - {{ a.last_error_time }}
  {{ a.error_message }}

  {% endfor %}
```

Eine ausführlichere Variante, geteilt von Community-Mitglied ArnaudFeld
([Forum smarterkram.de](https://community.smarterkram.de/t/automation-monitor-neue-hacs-integration-fuer-fehlgeschlagene-automationen/551/8)) -
eine Überschrift mit der aktuellen Anzahl Fehler, ein Block pro
fehlgeschlagener Automation (Name, entity_id, Fehler-Schritt,
formatierter Zeitstempel, Fehlermeldung) und eine Erfolgsmeldung, wenn
nichts zu melden ist:

```yaml
type: markdown
content: >
  {% set monitor_entity = 'sensor.failed_automations' %}
  {% set failed_list = state_attr(monitor_entity, 'automations') %}
  {% if failed_list is defined and failed_list and failed_list | length > 0 %}
    # 🚨 Fehlgeschlagene Automatisierungen ({{ failed_list | length }})

    {% for item in failed_list %}
      ### ❌ {{ item.name }}
      * **Entität:** `{{ item.entity_id }}`
      * **Fehler-Schritt:** `{{ item.error_step }}`
      * **Zeitpunkt:** {{ as_timestamp(item.last_error_time) | timestamp_custom('%d.%m.%Y um %H:%M Uhr') }}

      > **Fehlermeldung:**
      > `{{ item.error_message }}`

      ---
    {% endfor %}
  {% else %}
    # ✅ Automatisierungs-Monitor

    🎉 **Alles super!** Aktuell wurden keine fehlerhaften Automatisierungen erfasst.
  {% endif %}
```

Dasselbe Muster für den Sensor der verknüpften Entitäten, über sein
Attribut `entities`:

```yaml
type: markdown
content: >
  {% for e in state_attr('sensor.linked_entities_unavailable', 'entities') %}
  **{{ e.name }}** - nicht verfügbar seit {{ e.unavailable_since }}
  Verwendet von: {{ e.referenced_by | join(', ') }}

  {% endfor %}
```

## Mitmachen

Implementierungsnotizen und die Prüfung von internem HA-Verhalten hinter
den nicht offensichtlichen Entscheidungen in diesem Code stehen in
[TECHNICAL.md](TECHNICAL.md) (Englisch).

1. Forke das Repository
2. Lege `custom_components/automation_monitor` in `config/custom_components/` deiner HA-Installation
3. Starte Home Assistant nach Änderungen an einer `.py`-Datei neu - die
   Integration unter Einstellungen → Geräte & Dienste neu zu laden reicht
   **nicht**, denn dabei wird das bereits importierte Modul erneut
   ausgeführt, statt es von der Festplatte neu einzulesen
4. Führe vor einem PR `pytest` aus (vorher bei Bedarf `pip install -r requirements_test.txt`)
5. Öffne einen Pull Request

## Lizenz

[MIT](LICENSE)
