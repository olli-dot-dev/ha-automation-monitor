# Automation Monitor

<p align="center">
  <img src="custom_components/automation_monitor/brand/icon.png" width="96" alt="Automation Monitor logo">
</p>

[![hacs_badge](https://img.shields.io/badge/HACS-Default-41BDF5.svg)](https://github.com/hacs/integration)
[![GitHub release](https://img.shields.io/github/v/release/olli-dot-dev/ha-automation-monitor)](https://github.com/olli-dot-dev/ha-automation-monitor/releases)
![Maintenance](https://img.shields.io/maintenance/yes/2027.svg)

**English** | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Euskara](README.eu.md)

A lightweight Home Assistant custom integration (HACS) with two structured
sensors: one detects failed automation runs from trace data, the other
proactively flags entities referenced by your automations/scripts/scenes
that are stuck `unavailable` - a failure mode the trace-based sensor cannot see at
all (see Linked entity unavailability detection). Optional Repairs issues,
toggled independently per sensor (see Repairs issues), plus Logbook/Activity
history for both, on by default (see Logbook), and a ready-made
dashboard card with configurable fields and filters (see Dashboard card) -
no retention logic beyond that. Detection and structured exposure is the
focus; you can just as well display or act on the data yourself (a
Markdown card using the Markdown card templates below, `auto-entities`,
your own automations, ...).

<img src="assets/card-overview.png" width="460" alt="Dashboard card showing failed automations and unavailable linked entities">

See [CHANGELOG.md](CHANGELOG.md) for release notes.

Complementary to [Watchman](https://github.com/dummylabs/thewatchman),
which checks *statically* for missing entities/services in your config.
Automation Monitor covers the other half: *runtime* errors when an
automation actually runs.

## In plain terms

Two different things can go wrong with an automation, and this
integration watches for both:

1. **"It ran, and it broke."** Your automation actually fired, and
   something inside it went wrong (a light didn't respond, a step threw
   an error). Like turning a car's key and hearing the engine cough.
   → watched by **`sensor.failed_automations`**.
2. **"It's already broken, waiting to happen."** A light, switch, or
   other device your automation *uses* has gone offline - but no
   automation has tried to use it yet, so nothing has failed *yet*.
   Like a flat tire on a parked car: broken right now, you just haven't
   driven anywhere to notice.
   → watched by **`sensor.linked_entities_unavailable`**.

Each is its own sensor, and they run completely independently of each
other - use either one on its own, or both together:

| Sensor | Catches | Example |
| --- | --- | --- |
| `sensor.failed_automations` | An automation ran and something in it errored out | A script step calls a service that fails |
| `sensor.linked_entities_unavailable` | A device an automation *would use* is offline, whether or not that automation has run | A Zigbee light drops off the network |

Both show up as data (a sensor with a list), not as a fix. This
integration never changes anything in your house - it only watches and
reports. What you do with that report (a notification, a dashboard, a
follow-up automation) is entirely up to you.

**What this can't do:** it can't catch a mistake *before* you save it
(a typo'd device name, a setting that doesn't exist) - that's a config
check, and HA's own Settings → System → Repairs (or the separate
Watchman add-on) already does that well. This integration only speaks
up once something has actually gone wrong, or is already sitting broken.

## Why not just use Watchman / HA's built-in Repairs?

Both check for problems *before* you run into them, but only for
**static** config mistakes (a typo'd service name, a missing entity) -
the same category [Watchman](https://github.com/dummylabs/thewatchman)
covers. Automation Monitor is for the other half: problems that only
show up at **runtime**, with a perfectly valid config - a template that
hits `None` depending on live state, a deliberate `stop: ... error: true`,
a cloud integration failing due to its own backend issues. See
[TECHNICAL.md](TECHNICAL.md#why-not-just-use-watchman--has-built-in-repairs)
for the full comparison, including how this integration's own optional
Repairs issues (see Repairs issues below) differ from HA's static ones.

## Requirements

- Home Assistant 2024.1 or newer
- For installing via the Marketplace: Home Assistant 2026.11 or newer (built in),
  or [HACS](https://hacs.xyz/) on older versions; not required for a manual install

## Installation

### Marketplace (Home Assistant 2026.11 and newer)

Since 2026.11, HACS is built into Home Assistant as the **Marketplace**.

[![Open your Home Assistant instance and open a repository in the Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=olli-dot-dev&repository=ha-automation-monitor&category=integration)

Automation Monitor is listed in the Marketplace, no custom repository needed.
Click the badge above, or find it by hand:

1. Go to **Settings → Marketplace**
2. Search for **Automation Monitor**
3. Open it and click **Install**

If Home Assistant asks for a restart under **Settings → System → Repairs**, restart once.

On Home Assistant before 2026.11 with HACS: open **HACS**, search for
**Automation Monitor**, download, restart.

### Manual

1. Copy the `custom_components/automation_monitor` folder into your HA `config/custom_components/` directory
2. Restart Home Assistant

## Setup

After installation and restart:

1. Go to **Settings → Devices & Services → + Add Integration**
2. Search for **Automation Monitor** and click it
3. Confirm - no configuration needed to enable it

Both `sensor.failed_automations` and `sensor.linked_entities_unavailable`
appear immediately. To change any setting afterward, open the
integration's entry and click **Configure** (see Configuration).

## Dashboard card

The integration ships its own dashboard card and loads it automatically -
no separate download, no manual dashboard resource. After installing or
updating, reload the browser once (the card is versioned with the
integration).

Add it via **Edit dashboard → Add card → Automation Monitor**, or in YAML:

```yaml
type: custom:automation-monitor-card
```

That shows both lists (failed automations, unavailable linked entities),
a count badge per sensor in the header, the paused labels (see
Conditional monitoring), and a short "all good" message when there's
nothing to report. Tapping an entry opens the automation editor (failed
automation) or the device page (unavailable entity).

Everything is configurable in the visual editor or in YAML:

<img src="assets/card-editor.png" width="420" alt="Visual card editor with the Filters section expanded">

All options are optional:

| Option | Default | Description |
| --- | --- | --- |
| `title` | `Automation Monitor` | Card title; `""` hides it |
| `sections` | `[failed, linked]` | Which lists to show, in this order |
| `failed_fields` | `[last_error_time, error_message]` | Lines per failed automation, below its name: any of `entity_id`, `error_step`, `last_error_time`, `error_message`, `consecutive_failures` |
| `linked_fields` | `[unavailable_since, referenced_by]` | Lines per unavailable entity: any of `entity_id`, `state`, `unavailable_since`, `referenced_by` |
| `sort` | `newest` | `newest`, `oldest` or `name` |
| `time_format` | `relative` | `relative` ("5 minutes ago") or `absolute` |
| `max_items` | `0` | Max. entries per list, `0` = all |
| `tap_action` | `default` | `default` (editor/device page), `more_info` or `none` |
| `show_search` | `false` | Search field in the card, filters as you type |
| `show_paused_labels` | `true` | Show paused conditional labels |
| `show_reset_button` | `false` | Reset button per failed automation (calls `automation_monitor.reset`) |
| `hide_if_empty` | `false` | Hide the whole card when there's nothing to report |
| `empty_message` | - | Own text instead of the "all good" message |
| `failed_entity` / `linked_entity` | `sensor.failed_automations` / `sensor.linked_entities_unavailable` | Only needed if you renamed the sensors |

**Filters** - all combined with AND; entity patterns are entity_ids with
`*` as wildcard, as a list or comma-separated:

| Option | Applies to | Description |
| --- | --- | --- |
| `include_entities` | both | Only these entities (the automation, or the unavailable entity) |
| `exclude_entities` | both | Hide these entities |
| `labels` | both | Only entries with at least one of these labels (label IDs; entity or its device) |
| `exclude_labels` | both | Hide entries with one of these labels |
| `search` | both | Fixed text filter on name, entity_id and error text / referencing automations |
| `error_contains` | failed | Only failures whose error message contains one of these texts |
| `min_consecutive_failures` | failed | Only failures with at least this many failures in a row |
| `min_unavailable_minutes` | linked | Only entities unavailable for at least this long |
| `referenced_by` | linked | Only entities used by matching automations/scripts/scenes |

A card limited to one list, filtered to matching automations, with all
fields, absolute times and the search field:

<img src="assets/card-filtered.png" width="460" alt="Filtered card showing one failed automation with all fields and a search field">

Example - one card per area of the house, only what's been broken for a
while, hidden when everything is fine:

```yaml
type: custom:automation-monitor-card
title: Garden
include_entities: automation.garden_*, switch.garden_*
min_unavailable_minutes: 60
failed_fields: [error_step, last_error_time, error_message]
show_reset_button: true
hide_if_empty: true
```

Card texts are in English and German, following your profile language.

## Usage

Both sensors work passively once installed - there's nothing to trigger
manually day to day:

- **`sensor.failed_automations`** reflects currently-failing automations in
  its `automations` attribute; see Dashboard card above, or Recommended
  notification automation / Markdown card templates below, for
  ready-to-use ways to surface it on a dashboard or as a notification
- **A consolidated automation with several independent triggers** (e.g.
  one automation reacting separately to presence, a remote, and the sun's
  position via a `choose:`) can appear more than once in `automations` at
  the same time - one entry per currently-failing trigger, not one entry
  per automation. A successful run on a *different* trigger no longer
  clears an unrelated trigger's still-tracked failure just because they
  happen to share one automation entity_id
- **`sensor.linked_entities_unavailable`** reflects entities referenced by
  your automations/scripts/scenes that have been unreachable past the
  configured threshold, in its `entities` attribute
- With **conditional monitoring** set up, both sensors also list the
  labels that are paused right now in their `paused_labels` attribute
  (see Configuration → Conditional monitoring)
- Call `automation_monitor.reset` to clear a stuck failure entry (or
  entries) without waiting for a restart or a successful re-run (see
  Actions)
- Call `automation_monitor.rebuild_linked_entities` right after editing a
  script's content, to pick up the change immediately instead of waiting
  for the periodic safety-net rebuild (see Actions)
- **A Home Assistant restart resets both sensors** - no persistence
  across restarts, by design. `sensor.failed_automations` starts empty
  (only reacts to a fresh trigger, not whatever was already broken
  before). For `sensor.linked_entities_unavailable`, a device that's been
  broken for days typically needs to wait out the full threshold *again*
  after a restart, since most entities get a fresh timestamp from their
  own integration when HA starts up.

## Failure classification

Only genuine runtime errors count as "failed" - read as HA's trace
`script_execution` result, not string-matched log text. A mid-run
`condition:` action not being met is *not* a failure (intended
behaviour); a `stop: ... error: true`, an unhandled exception, or a step
that used `continue_on_error: true` to swallow a real error all *are*.
See [TECHNICAL.md](TECHNICAL.md#failure-classification) for the full
`script_execution` value table and the reasoning behind each one -
including why this needed live testing to get right, since a first
attempt at telling "intended stop" and "real abort" apart from the trace
data alone turned out to be wrong.

Classifying a run as a failure doesn't necessarily flag it right away: a
second, independent setting - the failure streak threshold (default 1,
i.e. flag on the very first failure) - decides how many *consecutive*
failures an automation needs before `sensor.failed_automations` actually
reports it, with an optional per-entity override for particularly flaky
devices. See Configuration.

A third, separate mechanism: **ignored error texts** (General settings) -
a list of free-text substrings checked against a failure's error message.
If any one matches, that run is treated as if it never happened at all
(no streak change, not flagged) - even though it's a genuine failure.
Useful for one specific, known-flaky error (e.g. a transient connection
error from a particular device) you want to silence without losing
coverage of every *other* way that automation could fail, unlike
excluding the whole automation (see Configuration → Automations) or a
whole entity/device (see Configuration → Entities).

Uses HA's trace API rather than parsing log messages (fragile - free
text, language-dependent, changes between HA versions) - see
[TECHNICAL.md](TECHNICAL.md#data-source) for how that's implemented and
what to check first if this breaks on a future HA version.

## Linked entity unavailability detection

A second, independent sensor for a failure mode the trace-based sensor
above cannot see at all: a service call targeting an entity that's
currently `unavailable` (e.g. an unresponsive Zigbee/Wi-Fi device) is
silently skipped by HA's core service dispatch, with no trace error, log
warning, or other signal. This sensor takes a proactive approach instead
of waiting for an automation to run and fail: it finds every entity
referenced by your automations, scripts, and scenes, watches their
state, and flags any that have been continuously `unavailable` (**not**
`unknown` - that's often legitimate, e.g. right after a restart) for
longer than a configurable threshold (default 15 minutes).

See [TECHNICAL.md](TECHNICAL.md#linked-entity-unavailability-detection-mechanism)
for exactly how entities are resolved (including device/area targets),
how the reference map stays fresh, and the reasoning behind each
Configuration option below.

## Configuration

Click **Configure** on the integration's entry (Settings → Devices &
Services → Automation Monitor) to open a menu with four entries
(General settings, Entities, Automations, Conditional monitoring):

![Options menu: General settings, Entities, Automations](assets/options-menu.png)

### General settings

Settings that aren't clearly entity- or automation-specific: the
`linked_entities_unavailable` threshold (see Linked entity unavailability
detection), excluded labels (affects *both* sensors at once - see below
for how that differs from the entity-/automation-specific settings),
whether to open a Repairs issue per sensor (see Repairs issues), the
global failure streak threshold, and ignored error texts (see Failure
classification for both).

![General settings screen](assets/options-general.png)

### Entities

Entity-level settings - picked here, values entered on a second screen
since HA's selectors have no single widget for "entity + number":

![Entities settings screen](assets/options-entities.png)

- **Ignored entities** - only affects `sensor.linked_entities_unavailable`
  (see Linked entity unavailability detection)
- **Entities with an individual streak threshold** - only affects
  `sensor.failed_automations`: overrides the global default from General
  settings for automations that touch this specific entity - useful for
  one specific flaky device (e.g. a Zigbee mesh outlier) without raising
  the threshold for every automation. See
  [TECHNICAL.md](TECHNICAL.md#per-entity-streak-threshold-override) for
  matching details and what happens with multiple overrides.

### Automations

Automation-level settings, same picker-then-detail-screen shape as
Entities above:

![Automations settings screen](assets/options-automations.png)

- **Skip automations that are turned off** - only affects
  `sensor.linked_entities_unavailable` (see Linked entity unavailability
  detection)
- **Automations with individual per-sensor exclusion** - pick automations
  here, then choose on the next screen which sensor(s) each one should be
  excluded from. Unlike an excluded label (General settings, always
  excludes from *both* sensors), this lets an automation be excluded from
  just one - e.g. a known-flaky automation excluded from
  `sensor.failed_automations` while its referenced entities are still
  tracked by `sensor.linked_entities_unavailable` (other automations may
  reference the same entities).

### Conditional monitoring

Labels whose automations/entities/devices are only monitored **while a
sensor has a specific state** - pick the labels here, then enter each
one's sensor and state(s) on the next screen.

Typical use case: leaving home switches off several smart plugs. Every
automation touching a device behind one of them (HomePods, ...) used to
show up as failed, and the devices themselves as unavailable, although
nothing was actually broken. Put a label like "Presence dependent" on
those automations (and/or on the devices), tie it to e.g.
`binary_sensor.home_occupied` = `on`, and they're simply not checked
while nobody is home.

While a label's condition is **not** met, everything carrying it is
treated exactly like an excluded label (General settings), both sensors:

- **Automation with the label**: its runs aren't classified
  (`sensor.failed_automations`), and it isn't used as a source for
  `sensor.linked_entities_unavailable`. Failures already tracked for it
  are cleared the moment the condition becomes unmet - e.g. a failure
  caused by the plug switching off a few seconds before presence flips
  to "away".
- **Entity or device with the label**: not tracked by
  `sensor.linked_entities_unavailable`.

Each label has its own sensor and state(s), so different labels can be
tied to different sensors, e.g.:

| Label | Sensor | Monitored while |
| --- | --- | --- |
| Presence dependent | `binary_sensor.home_occupied` | `on` |
| Office | `binary_sensor.office_occupied` | `on` |
| Holiday home | `person.alex` | `home`, `holiday_home` |

Details:

- **States** are raw states, not the displayed/translated ones (`on`/
  `off`, `home`/`not_home`, ...). Several can be given, separated by
  commas - the condition is met if the sensor is in any of them.
- **Several conditional labels** on one object: it's only monitored while
  *all* of their conditions are met.
- **Sensor unavailable, unknown or missing**: monitoring stays active
  (fail-open), so a broken presence sensor can't silently switch
  monitoring off for good.
- **Grace period** (default 5 minutes, 0 disables it): after the
  condition is met again, `sensor.failed_automations` still ignores
  labeled automations for this long - devices powered back on by the
  same "arrived home" event need a moment to boot, and arrival
  automations using them would otherwise fail exactly in that window.
  It only starts on an actual change from *not met* to *met* - not when
  the sensor switches between two allowed states (e.g. `home` →
  `holiday_home`), and not after a Home Assistant restart.
  For `sensor.linked_entities_unavailable`, the regular unavailable
  threshold does the same job: it counts from the moment monitoring
  resumed, not from when the (possibly hours-unavailable) device last
  changed state.
- Changing a label on an automation/entity/device takes effect on the
  next run (failed automations) or the next rebuild of the reference map
  (linked entities, see Actions) - same as excluded labels.
- **Seeing what's paused**: both sensors have a `paused_labels`
  attribute - the names of the conditional labels that aren't monitored
  right now (empty list when everything is checked). For
  `sensor.failed_automations` this includes labels still inside the
  grace period, and it updates by itself the moment the grace period
  ends. Handy to tell "0 failures" apart from "0 failures, but part of
  the house isn't being checked", e.g. in a Markdown card:

  ```jinja
  {% set paused = state_attr('sensor.failed_automations', 'paused_labels') %}
  {% if paused %}Paused: {{ paused | join(', ') }}{% endif %}
  ```
- **Logbook**: a failure or unavailable entity dropped because its
  monitoring got paused is logged as "no longer monitored for now
  (conditional monitoring paused)", not as "recovered"/"became available
  again" - nothing was actually fixed (see Logbook).

## Repairs issues

Two independent toggles under General settings (see Configuration), off
by default: one for `sensor.failed_automations`, one for
`sensor.linked_entities_unavailable`. Enable either, both, or neither -
they don't affect each other.

Shows up under **Settings → System → Repairs** - admin-only, unlike the
persistent (bell-icon) notification this replaced (that HA component has
no per-user/admin targeting at all - see
[TECHNICAL.md](TECHNICAL.md#repairs-issues-internals) for why that
mattered enough to migrate away from entirely).

![Repairs overview: one open issue reported by Automation Monitor](assets/repairs-overview.png)

One issue per currently-failed automation / currently-unavailable linked
entity - not one combined card the way the old notification worked.
Matches how the Repairs page already presents multiple issues as
separate, individually-dismissible rows:

- Created the moment an automation/entity is flagged, updated in place on
  every subsequent failure (fresh error message/timestamp - the issue_id
  stays the same, so it's the same row, not a new one piling up), and
  automatically deleted once it resolves: a successful run, the entity
  becoming available again, or the `reset` action clearing it (see
  Actions). Also deleted when conditional monitoring pauses the
  automation/entity (see Configuration → Conditional monitoring).
- Opening an issue shows the full detail, including a clickable link
  straight to the automation editor (or, for a linked entity, its device
  page) and, for a linked entity, which automation(s)/script(s)
  reference it:

  ![Repairs issue detail, with a clickable link to the automation editor](assets/repairs-detail.png)

- Turning a toggle off clears every open issue for that sensor
  immediately, even if some were currently open.
- Saving *any* option (even an unrelated one, like the threshold) does
  **not** clear already-open issues that are still genuinely true -
  each sync only touches issues under its own sensor's prefix, diffing
  against what the sensor currently reports rather than clearing
  everything and starting over.
- **"Ignorieren"/"Ignore" on an issue** hides it from the main Repairs
  list without deleting anything, and - unlike you might expect - it
  *stays* hidden even through repeated updates of the same problem (fresh
  error message/timestamp on each new failure). It only reappears once
  the issue is actually deleted and later re-created from scratch, i.e.
  the automation/entity has to genuinely recover at least once before
  failing again. See
  [TECHNICAL.md](TECHNICAL.md#what-ignorierenignore-on-an-issue-actually-does)
  for how that's verified against HA's own source.

Severity is always `warning` (not `critical`) - a real problem worth
looking at, but not something that took HA itself down. Detection only,
same as the sensors: no "fix" flow is offered, the issue is just a
pointer to the same underlying problem the sensor already tracks - go
use the editor link, fix the automation/device, and the issue clears
itself once resolved.

This is meant for a quick, always-on-if-you-want-it admin view, not a
push alert to your phone - for that, see Recommended notification
automation below, which you can run alongside these toggles (they don't
conflict; one opens a Repairs entry, the other fires a one-off push
notification per new failure).

## Logbook

Both sensors fire an entry to HA's built-in **Settings → Activity** page
(called **Logbook** in older HA versions - the sidebar entry was renamed
to "Activity"/"Aktivität" in a more recent frontend release; the
underlying page and URL are still `logbook`) once per genuine
flag/resolve *transition* - not on every repeated update of an
already-open issue, so it reads as real history rather than noise:

- `sensor.failed_automations`: "**\<name\>** failed: \<error message\>" /
  "**\<name\>** recovered"
- `sensor.linked_entities_unavailable`: "**\<name\>** became unavailable
  (referenced by an automation/script/scene)" / "**\<name\>** became
  available again"

If an entry goes away only because conditional monitoring paused it (see
Configuration → Conditional monitoring), the entry reads "no longer
monitored for now (conditional monitoring paused)" instead, and the
underlying `automation_monitor_failure_resolved`/
`automation_monitor_linked_entity_available` event carries
`reason: monitoring_paused` (otherwise `reason: resolved`) - so your own
automations listening for those events can tell the two apart.

On by default and independent of the Repairs-issue toggles above (General
settings) - you can have Activity history without Repairs pop-ups, or the
other way around. No configuration, same as HA's own built-in
`automation_triggered` Logbook entries.

## Language

English, German, French, Spanish and Basque (`en`/`de`/`fr`/`es`/`eu`) so
far - German was added first, requested by a German-speaking user who found the
(English-only, at the time) notifications hard to follow. Automatically
follows HA's own system language (Settings → System → General →
Language, `hass.config.language`) - nothing to configure. Falls back to
English for any other language.

Entity names, the Options dialog, and Repairs issue titles/descriptions
all go through HA's own built-in translation system - nothing special
here, even though Repairs issue text is generated at runtime from live
data (error message, timestamp, link) rather than static form text. See
[TECHNICAL.md](TECHNICAL.md#language-mechanism) for how that works and
why it replaced an earlier hand-rolled approach. Entity/automation
*names* and error messages themselves are never translated (they're your
own data, or another integration's error text).

Adding another language: add `translations/<lang>.json` mirroring
`translations/en.json` - covers entity names, the Options dialog, and
Repairs issue text together, no separate mechanism to update.

## Actions

`automation_monitor.reset` clears currently tracked failures without
waiting for a restart or for each automation to succeed again - also
resets its consecutive-failure streak count (see Configuration /
Failure classification) back to zero, so it doesn't immediately re-flag
itself on the next failure:

- No target: clears all currently tracked failures.
- `entity_id: automation.xyz`: clears all of that automation's entries, if
  any - a consolidated automation with several independent triggers (see
  Usage above) can have more than one tracked at once.

`automation_monitor.rebuild_linked_entities` immediately rebuilds the
automation/script/scene → referenced-entity map used by the
linked-entities sensor, instead of waiting for the periodic 20-minute
safety-net rebuild. No target/fields - useful right after editing a
script's or scene's content (see Linked entity unavailability detection
for why scripts and scenes specifically need this).

## Updating

Installed via HACS (recommended, see Installation)? HACS creates its own
update entity for every repository it manages, custom repositories
included - look for an entity along the lines of
`update.automation_monitor_update` (exact name may vary), which can
actually install the new version, unlike a from-scratch GitHub-polling
entity this project used to ship (removed in v0.9.0 for exactly this
reason - see CHANGELOG). You can also just check the HACS panel itself.

Installed manually (no HACS)? There's no automatic update detection at
all - watch the [Releases page](https://github.com/olli-dot-dev/ha-automation-monitor/releases)
or [CHANGELOG.md](CHANGELOG.md), and repeat the Manual installation steps
with the new version when you want to update.

## Recommended notification automation (documentation only, not part of the integration)

Want a push notification to your phone instead of (or alongside) the
built-in Repairs-issue toggles from Repairs issues above? Use this - a
Repairs issue is admin-only and lives in Settings → System → Repairs,
not something that pushes to your phone. Fires only when the failure
count *increases* (a genuinely new failure),
not on every state write and not when the count drops from a reset or a
retry succeeding. Diffs the `automations` list against its previous value
so the notification only covers the newly-added entries, even if several
failures land in the same update.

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
        - action: notify.notify  # replace with your actual notify target, e.g. notify.mobile_app_your_phone
          data:
            title: "Automation failed: {{ repeat.item.name }}"
            message: >
              {{ repeat.item.error_message }}
              ({{ repeat.item.error_step }}, {{ repeat.item.last_error_time }})
mode: queued
```

Replace `notify.notify` with a specific notify target (e.g.
`notify.mobile_app_your_phone`). `mode: queued` so that failures arriving
in quick succession each still get their own notification instead of
cancelling one another.

## Markdown card templates (documentation only, not part of the integration)

An alternative to the Dashboard card above: plain Markdown cards with
templates, if you'd rather build the display yourself. They show the
same data.

```yaml
type: markdown
content: >
  {% for a in state_attr('sensor.failed_automations', 'automations') %}
  **{{ a.name }}** - {{ a.last_error_time }}
  {{ a.error_message }}

  {% endfor %}
```

A more detailed variant, shared by community member ArnaudFeld
([smarterkram.de forum](https://community.smarterkram.de/t/automation-monitor-neue-hacs-integration-fuer-fehlgeschlagene-automationen/551/8)) -
a heading with the current failure count, one block per failed automation
(name, entity_id, error step, formatted timestamp, error message), and a
success message when there's nothing to report:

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

Same pattern for the linked-entities sensor, using its `entities` attribute:

```yaml
type: markdown
content: >
  {% for e in state_attr('sensor.linked_entities_unavailable', 'entities') %}
  **{{ e.name }}** - unavailable since {{ e.unavailable_since }}
  Used by: {{ e.referenced_by | join(', ') }}

  {% endfor %}
```

## Contributing

See [TECHNICAL.md](TECHNICAL.md) for implementation notes and
internal-HA-behavior verification behind the non-obvious decisions in
this codebase.

1. Fork the repository
2. Drop `custom_components/automation_monitor` into your HA `config/custom_components/`
3. Restart Home Assistant after changes to any `.py` file - reloading the
   integration from Settings → Devices & Services is **not** enough, since
   a reload re-runs the already-imported module rather than re-reading it
   from disk
4. Run `pytest` (`pip install -r requirements_test.txt` first if needed) before opening a PR
5. Open a pull request

## License

[MIT](LICENSE)
