/*
 * Automation Monitor card - Lovelace card for the two sensors of the
 * Automation Monitor integration. Shipped with and registered by the
 * integration itself (see __init__.py `_async_register_card`), no
 * separate install. Plain custom element, no build step, no external
 * imports.
 */

const CARD_VERSION = "0.13.0";

const DEFAULTS = {
  failed_entity: "sensor.failed_automations",
  linked_entity: "sensor.linked_entities_unavailable",
  sections: ["failed", "linked"],
  failed_fields: ["last_error_time", "error_message"],
  linked_fields: ["unavailable_since", "referenced_by"],
  sort: "newest",
  time_format: "relative",
  max_items: 0,
  show_search: false,
  show_paused_labels: true,
  show_reset_button: false,
  hide_if_empty: false,
  tap_action: "default",
};

const FAILED_FIELDS = [
  "entity_id",
  "error_step",
  "last_error_time",
  "error_message",
  "consecutive_failures",
];
const LINKED_FIELDS = ["entity_id", "state", "unavailable_since", "referenced_by"];

const STRINGS = {
  en: {
    title: "Automation Monitor",
    failed: "Failed automations",
    linked: "Unavailable linked entities",
    all_ok: "All good - nothing to report.",
    no_match: "No entries match the filter.",
    paused: "Paused",
    search: "Search",
    reset: "Reset",
    entity_missing: "Entity not found",
    more: "more",
    f_entity_id: "Entity",
    f_error_step: "Step",
    f_last_error_time: "Time",
    f_error_message: "Error",
    f_consecutive_failures: "Failures in a row",
    f_state: "State",
    f_unavailable_since: "Unavailable since",
    f_referenced_by: "Used by",
    // editor
    e_title: "Title",
    e_sections: "Lists to show",
    e_failed_entity: "Failed automations sensor",
    e_linked_entity: "Linked entities sensor",
    e_display: "Display",
    e_failed_fields: "Fields for failed automations",
    e_linked_fields: "Fields for unavailable entities",
    e_sort: "Sort order",
    e_time_format: "Time format",
    e_max_items: "Max. entries per list (0 = all)",
    e_tap_action: "On tap",
    e_show_search: "Show search field",
    e_show_paused_labels: "Show paused labels",
    e_show_reset_button: "Show reset button (failed automations)",
    e_hide_if_empty: "Hide card when there is nothing to report",
    e_empty_message: "Message when there is nothing to report",
    e_filters: "Filters",
    e_include_entities: "Only these entities (entity_id, * as wildcard, comma-separated)",
    e_exclude_entities: "Exclude entities (entity_id, * as wildcard, comma-separated)",
    e_labels: "Only with one of these labels",
    e_exclude_labels: "Exclude labels",
    e_search: "Fixed text filter (name, entity_id, error)",
    e_error_contains: "Only errors containing (comma-separated)",
    e_entities: "Sensors",
    e_min_consecutive_failures: "Min. failures in a row",
    e_min_unavailable_minutes: "Min. minutes unavailable",
    e_referenced_by: "Only entities used by (entity_id, * as wildcard, comma-separated)",
    o_newest: "Newest first",
    o_oldest: "Oldest first",
    o_name: "Name",
    o_relative: "Relative",
    o_absolute: "Date and time",
    o_default: "Open editor / device",
    o_more_info: "More info",
    o_none: "Nothing",
  },
  de: {
    title: "Automation Monitor",
    failed: "Fehlgeschlagene Automationen",
    linked: "Nicht verfügbare verknüpfte Entitäten",
    all_ok: "Alles in Ordnung - nichts zu melden.",
    no_match: "Keine Einträge passen zum Filter.",
    paused: "Pausiert",
    search: "Suchen",
    reset: "Zurücksetzen",
    entity_missing: "Entität nicht gefunden",
    more: "weitere",
    f_entity_id: "Entität",
    f_error_step: "Schritt",
    f_last_error_time: "Zeitpunkt",
    f_error_message: "Fehler",
    f_consecutive_failures: "Fehler in Folge",
    f_state: "Zustand",
    f_unavailable_since: "Nicht verfügbar seit",
    f_referenced_by: "Verwendet von",
    e_title: "Titel",
    e_sections: "Angezeigte Listen",
    e_failed_entity: "Sensor fehlgeschlagene Automationen",
    e_linked_entity: "Sensor verknüpfte Entitäten",
    e_display: "Darstellung",
    e_failed_fields: "Felder für fehlgeschlagene Automationen",
    e_linked_fields: "Felder für nicht verfügbare Entitäten",
    e_sort: "Sortierung",
    e_time_format: "Zeitformat",
    e_max_items: "Max. Einträge pro Liste (0 = alle)",
    e_tap_action: "Beim Antippen",
    e_show_search: "Suchfeld anzeigen",
    e_show_paused_labels: "Pausierte Labels anzeigen",
    e_show_reset_button: "Zurücksetzen-Button anzeigen (fehlgeschlagene Automationen)",
    e_hide_if_empty: "Karte ausblenden, wenn nichts zu melden ist",
    e_empty_message: "Text, wenn nichts zu melden ist",
    e_filters: "Filter",
    e_include_entities: "Nur diese Entitäten (entity_id, * als Platzhalter, kommagetrennt)",
    e_exclude_entities: "Entitäten ausschließen (entity_id, * als Platzhalter, kommagetrennt)",
    e_labels: "Nur mit einem dieser Labels",
    e_exclude_labels: "Labels ausschließen",
    e_search: "Fester Textfilter (Name, entity_id, Fehler)",
    e_error_contains: "Nur Fehler, die enthalten (kommagetrennt)",
    e_entities: "Sensoren",
    e_min_consecutive_failures: "Min. Fehler in Folge",
    e_min_unavailable_minutes: "Min. Minuten nicht verfügbar",
    e_referenced_by: "Nur Entitäten, verwendet von (entity_id, * als Platzhalter, kommagetrennt)",
    o_newest: "Neueste zuerst",
    o_oldest: "Älteste zuerst",
    o_name: "Name",
    o_relative: "Relativ",
    o_absolute: "Datum und Uhrzeit",
    o_default: "Editor / Gerät öffnen",
    o_more_info: "Details",
    o_none: "Nichts",
  },
};

function lang(hass) {
  const l = (hass && (hass.locale?.language || hass.language)) || "en";
  return STRINGS[l.split("-")[0]] ? l.split("-")[0] : "en";
}

function t(hass, key) {
  return STRINGS[lang(hass)][key] ?? STRINGS.en[key] ?? key;
}

function esc(value) {
  return String(value ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

function asList(value) {
  if (value === undefined || value === null || value === "") return [];
  if (Array.isArray(value)) return value.filter((v) => v !== "" && v !== null);
  return String(value)
    .split(",")
    .map((v) => v.trim())
    .filter(Boolean);
}

/* entity_id pattern: exact match, or `*` as wildcard. */
function globMatch(pattern, value) {
  const p = String(pattern).trim().toLowerCase();
  const v = String(value ?? "").toLowerCase();
  if (!p.includes("*")) return p === v;
  const re = new RegExp(
    "^" + p.split("*").map((s) => s.replace(/[.+?^${}()|[\]\\]/g, "\\$&")).join(".*") + "$"
  );
  return re.test(v);
}

function matchesAny(patterns, value) {
  return patterns.some((p) => globMatch(p, value));
}

function parseTime(value) {
  const ms = Date.parse(value);
  return Number.isNaN(ms) ? null : ms;
}

function formatTime(hass, value, mode) {
  const ms = parseTime(value);
  if (ms === null) return esc(value);
  const locale = hass?.locale?.language || hass?.language || "en";
  const absolute = new Date(ms).toLocaleString(locale, {
    dateStyle: "short",
    timeStyle: "short",
  });
  if (mode === "absolute") return esc(absolute);
  const diffSec = Math.round((ms - Date.now()) / 1000);
  const abs = Math.abs(diffSec);
  const rtf = new Intl.RelativeTimeFormat(locale, { numeric: "auto" });
  let text;
  if (abs < 60) text = rtf.format(diffSec, "second");
  else if (abs < 3600) text = rtf.format(Math.round(diffSec / 60), "minute");
  else if (abs < 86400) text = rtf.format(Math.round(diffSec / 3600), "hour");
  else text = rtf.format(Math.round(diffSec / 86400), "day");
  return `<span title="${esc(absolute)}">${esc(text)}</span>`;
}

class AutomationMonitorCard extends HTMLElement {
  constructor() {
    super();
    this.attachShadow({ mode: "open" });
    this._query = "";
    this._lastKey = null;
    this._tick = null;
  }

  static getStubConfig() {
    // All display defaults spelled out, so the visual editor shows them
    // as they actually apply (it only sees the stored config, not
    // DEFAULTS). Sensor entity_ids stay implicit.
    const { failed_entity, linked_entity, ...shown } = DEFAULTS;
    return JSON.parse(JSON.stringify(shown));
  }

  static getConfigForm() {
    // Labels go through the same STRINGS table as the card; the form
    // only receives `hass` via computeLabel's caller, so the language is
    // taken from the document (HA sets <html lang>).
    const L = (key) => {
      const l = (document.documentElement.lang || "en").split("-")[0];
      return (STRINGS[l] || STRINGS.en)[key] ?? STRINGS.en[key];
    };
    const opts = (values) => values.map((v) => ({ value: v, label: L(`o_${v}`) }));
    const fieldOpts = (values) => values.map((v) => ({ value: v, label: L(`f_${v}`) }));
    return {
      schema: [
        { name: "title", selector: { text: {} } },
        {
          name: "sections",
          selector: {
            select: {
              multiple: true,
              mode: "list",
              options: [
                { value: "failed", label: L("failed") },
                { value: "linked", label: L("linked") },
              ],
            },
          },
        },
        {
          name: "display",
          type: "expandable",
          flatten: true,
          icon: "mdi:eye",
          schema: [
            {
              name: "failed_fields",
              selector: {
                select: { multiple: true, mode: "list", options: fieldOpts(FAILED_FIELDS) },
              },
            },
            {
              name: "linked_fields",
              selector: {
                select: { multiple: true, mode: "list", options: fieldOpts(LINKED_FIELDS) },
              },
            },
            {
              type: "grid",
              name: "",
              schema: [
                {
                  name: "sort",
                  selector: { select: { mode: "dropdown", options: opts(["newest", "oldest", "name"]) } },
                },
                {
                  name: "time_format",
                  selector: { select: { mode: "dropdown", options: opts(["relative", "absolute"]) } },
                },
                { name: "max_items", selector: { number: { min: 0, max: 100, mode: "box" } } },
                {
                  name: "tap_action",
                  selector: {
                    select: { mode: "dropdown", options: opts(["default", "more_info", "none"]) },
                  },
                },
              ],
            },
            { name: "show_search", selector: { boolean: {} } },
            { name: "show_paused_labels", selector: { boolean: {} } },
            { name: "show_reset_button", selector: { boolean: {} } },
            { name: "hide_if_empty", selector: { boolean: {} } },
            { name: "empty_message", selector: { text: {} } },
          ],
        },
        {
          name: "filters",
          type: "expandable",
          flatten: true,
          icon: "mdi:filter-variant",
          schema: [
            { name: "include_entities", selector: { text: {} } },
            { name: "exclude_entities", selector: { text: {} } },
            { name: "labels", selector: { label: { multiple: true } } },
            { name: "exclude_labels", selector: { label: { multiple: true } } },
            { name: "search", selector: { text: {} } },
            { name: "error_contains", selector: { text: {} } },
            { name: "referenced_by", selector: { text: {} } },
            {
              type: "grid",
              name: "",
              schema: [
                { name: "min_consecutive_failures", selector: { number: { min: 1, mode: "box" } } },
                { name: "min_unavailable_minutes", selector: { number: { min: 0, mode: "box" } } },
              ],
            },
          ],
        },
        {
          name: "entities",
          type: "expandable",
          flatten: true,
          icon: "mdi:cog",
          schema: [
            { name: "failed_entity", selector: { entity: { domain: "sensor" } } },
            { name: "linked_entity", selector: { entity: { domain: "sensor" } } },
          ],
        },
      ],
      computeLabel: (schema) => L(`e_${schema.name}`) ?? schema.name,
    };
  }

  setConfig(config) {
    if (!config || typeof config !== "object") throw new Error("Invalid configuration");
    const sections = asList(config.sections ?? DEFAULTS.sections).filter((s) =>
      ["failed", "linked"].includes(s)
    );
    this._config = {
      ...DEFAULTS,
      ...config,
      sections: sections.length ? sections : DEFAULTS.sections,
      failed_fields: asList(config.failed_fields ?? DEFAULTS.failed_fields),
      linked_fields: asList(config.linked_fields ?? DEFAULTS.linked_fields),
    };
    this._lastKey = null;
    this._buildSkeleton();
    if (this._hass) this._render();
  }

  set hass(hass) {
    this._hass = hass;
    if (!this._config) return;
    // HA calls this on *every* state change in the house; only re-render
    // when one of our two sensors (or the language) actually changed.
    const c = this._config;
    const key = [
      hass.states[c.failed_entity],
      hass.states[c.linked_entity],
      lang(hass),
    ];
    if (
      this._lastKey &&
      key.length === this._lastKey.length &&
      key.every((v, i) => v === this._lastKey[i])
    ) {
      return;
    }
    this._lastKey = key;
    this._render();
  }

  connectedCallback() {
    // Keep relative times ("5 minutes ago") fresh without state changes.
    this._tick = setInterval(() => {
      if (this._hass && this._config?.time_format === "relative") this._render();
    }, 60000);
  }

  disconnectedCallback() {
    clearInterval(this._tick);
  }

  getCardSize() {
    const items = this.shadowRoot.querySelectorAll(".item").length;
    return 1 + Math.max(1, items);
  }

  getGridOptions() {
    return { columns: 12, min_columns: 6, rows: "auto" };
  }

  _buildSkeleton() {
    this.shadowRoot.innerHTML = `
      <style>
        :host { display: block; }
        :host([hidden]) { display: none; }
        ha-card { overflow: hidden; }
        .header {
          display: flex; align-items: center; justify-content: space-between;
          padding: 16px 16px 0; gap: 8px;
        }
        .title { font-size: var(--ha-card-header-font-size, 1.25rem); font-weight: 500; }
        .badges { display: flex; gap: 6px; }
        .badge {
          display: inline-flex; align-items: center; gap: 4px;
          border-radius: 12px; padding: 2px 8px; font-size: 0.85rem; font-weight: 500;
          background: var(--secondary-background-color);
        }
        .badge.bad { background: var(--error-color); color: var(--text-primary-color, #fff); }
        .badge.warn { background: var(--warning-color); color: var(--text-primary-color, #fff); }
        .badge ha-icon { --mdc-icon-size: 16px; }
        .search { padding: 8px 16px 0; }
        .search input {
          width: 100%; box-sizing: border-box; padding: 8px 10px; font: inherit;
          border: 1px solid var(--divider-color); border-radius: 8px;
          background: var(--card-background-color); color: var(--primary-text-color);
        }
        .body { padding: 8px 16px 16px; }
        .section-title {
          display: flex; align-items: center; gap: 6px;
          font-weight: 500; color: var(--secondary-text-color);
          margin: 12px 0 4px; font-size: 0.9rem; text-transform: uppercase; letter-spacing: 0.03em;
        }
        .section-title ha-icon { --mdc-icon-size: 18px; }
        .item {
          display: flex; gap: 8px; align-items: flex-start;
          padding: 8px 0; border-bottom: 1px solid var(--divider-color);
        }
        .item:last-child { border-bottom: none; }
        .item.clickable { cursor: pointer; }
        .item.clickable:hover .name { text-decoration: underline; }
        .item .main { flex: 1; min-width: 0; }
        .name { font-weight: 500; }
        .row { font-size: 0.9rem; color: var(--secondary-text-color); overflow-wrap: anywhere; }
        .row b { font-weight: 500; }
        .error { color: var(--error-color); }
        code { font-size: 0.85em; }
        button.reset {
          flex-shrink: 0; border: 1px solid var(--divider-color); border-radius: 6px;
          background: none; color: var(--primary-color); padding: 4px 8px; cursor: pointer; font: inherit;
          font-size: 0.85rem;
        }
        .empty { color: var(--secondary-text-color); padding: 8px 0; }
        .ok { display: flex; align-items: center; gap: 8px; padding: 8px 0; }
        .ok ha-icon { color: var(--success-color, #43a047); }
        .paused { font-size: 0.85rem; color: var(--secondary-text-color); padding-top: 8px; }
        .more { font-size: 0.85rem; color: var(--secondary-text-color); padding-top: 4px; }
        .warning { padding: 16px; color: var(--error-color); }
      </style>
      <ha-card>
        <div class="header">
          <div class="title"></div>
          <div class="badges"></div>
        </div>
        <div class="search" hidden><input type="search" /></div>
        <div class="body"></div>
      </ha-card>
    `;
    const input = this.shadowRoot.querySelector(".search input");
    input.value = this._query;
    input.addEventListener("input", (ev) => {
      this._query = ev.target.value;
      this._renderBody();
    });
    this.shadowRoot.querySelector(".body").addEventListener("click", (ev) => this._onClick(ev));
  }

  _render() {
    const root = this.shadowRoot;
    if (!root.querySelector("ha-card")) this._buildSkeleton();
    const c = this._config;
    const hass = this._hass;
    root.querySelector(".title").textContent = c.title ?? t(hass, "title");
    root.querySelector(".title").hidden = c.title === "";
    const search = root.querySelector(".search");
    search.hidden = !c.show_search;
    search.querySelector("input").placeholder = t(hass, "search");
    this._renderBody();
  }

  /* --- data ------------------------------------------------------- */

  _labelsOf(entityId, deviceId) {
    const hass = this._hass;
    const labels = new Set(hass.entities?.[entityId]?.labels || []);
    const dev = deviceId ?? hass.entities?.[entityId]?.device_id;
    if (dev) for (const l of hass.devices?.[dev]?.labels || []) labels.add(l);
    return labels;
  }

  _commonFilter(item, deviceId, texts) {
    const c = this._config;
    const include = asList(c.include_entities);
    const exclude = asList(c.exclude_entities);
    if (include.length && !matchesAny(include, item.entity_id)) return false;
    if (exclude.length && matchesAny(exclude, item.entity_id)) return false;

    const wanted = asList(c.labels);
    const unwanted = asList(c.exclude_labels);
    if (wanted.length || unwanted.length) {
      const labels = this._labelsOf(item.entity_id, deviceId);
      if (wanted.length && !wanted.some((l) => labels.has(l))) return false;
      if (unwanted.some((l) => labels.has(l))) return false;
    }

    const haystack = texts.join("\n").toLowerCase();
    for (const q of [c.search, this._query]) {
      const needle = String(q ?? "").trim().toLowerCase();
      if (needle && !haystack.includes(needle)) return false;
    }
    return true;
  }

  _failedItems() {
    const c = this._config;
    const state = this._hass.states[c.failed_entity];
    if (!state) return null;
    const errorContains = asList(c.error_contains).map((s) => String(s).toLowerCase());
    const minStreak = Number(c.min_consecutive_failures) || 0;
    return (state.attributes.automations || []).filter((a) => {
      if (minStreak && (a.consecutive_failures ?? 1) < minStreak) return false;
      const msg = String(a.error_message ?? "").toLowerCase();
      if (errorContains.length && !errorContains.some((s) => msg.includes(s))) return false;
      return this._commonFilter(a, undefined, [a.name, a.entity_id, a.error_message, a.error_step]);
    });
  }

  _linkedItems() {
    const c = this._config;
    const state = this._hass.states[c.linked_entity];
    if (!state) return null;
    const refs = asList(c.referenced_by);
    const minMinutes = Number(c.min_unavailable_minutes) || 0;
    return (state.attributes.entities || []).filter((e) => {
      if (minMinutes) {
        const since = parseTime(e.unavailable_since);
        if (since !== null && Date.now() - since < minMinutes * 60000) return false;
      }
      if (refs.length && !(e.referenced_by || []).some((r) => matchesAny(refs, r))) return false;
      const refNames = (e.referenced_by_details || []).map((d) => d.name);
      return this._commonFilter(e, e.device_id, [
        e.name,
        e.entity_id,
        ...(e.referenced_by || []),
        ...refNames,
      ]);
    });
  }

  _sorted(items, timeKey) {
    const c = this._config;
    const out = [...items];
    if (c.sort === "name") {
      out.sort((a, b) => String(a.name).localeCompare(String(b.name)));
    } else {
      const dir = c.sort === "oldest" ? 1 : -1;
      out.sort((a, b) => dir * ((parseTime(a[timeKey]) ?? 0) - (parseTime(b[timeKey]) ?? 0)));
    }
    return out;
  }

  /* --- rendering -------------------------------------------------- */

  _renderBody() {
    const c = this._config;
    const hass = this._hass;
    if (!hass || !c) return;
    const root = this.shadowRoot;
    const body = root.querySelector(".body");
    const badges = root.querySelector(".badges");

    const lists = {};
    const raw = {};
    for (const section of c.sections) {
      const entityId = section === "failed" ? c.failed_entity : c.linked_entity;
      raw[section] = hass.states[entityId];
      lists[section] = section === "failed" ? this._failedItems() : this._linkedItems();
    }

    let html = "";
    let badgeHtml = "";
    let total = 0;
    let anyRaw = false;
    const paused = new Set();

    for (const section of c.sections) {
      const entityId = section === "failed" ? c.failed_entity : c.linked_entity;
      const items = lists[section];
      if (items === null) {
        html += `<div class="warning">${esc(t(hass, "entity_missing"))}: <code>${esc(entityId)}</code></div>`;
        continue;
      }
      for (const l of raw[section].attributes.paused_labels || []) paused.add(l);
      const rawCount = section === "failed"
        ? (raw[section].attributes.automations || []).length
        : (raw[section].attributes.entities || []).length;
      if (rawCount) anyRaw = true;
      total += items.length;

      const icon = section === "failed" ? "mdi:robot-confused" : "mdi:lan-disconnect";
      badgeHtml += `<span class="badge ${items.length ? (section === "failed" ? "bad" : "warn") : ""}"
        title="${esc(t(hass, section))}"><ha-icon icon="${icon}"></ha-icon>${items.length}</span>`;

      if (!items.length) continue;
      const sorted = this._sorted(items, section === "failed" ? "last_error_time" : "unavailable_since");
      const max = Number(c.max_items) || 0;
      const shown = max ? sorted.slice(0, max) : sorted;
      if (c.sections.length > 1) {
        html += `<div class="section-title"><ha-icon icon="${icon}"></ha-icon>${esc(t(hass, section))}</div>`;
      }
      html += shown
        .map((item) => (section === "failed" ? this._failedRow(item) : this._linkedRow(item)))
        .join("");
      if (shown.length < sorted.length) {
        html += `<div class="more">+ ${sorted.length - shown.length} ${esc(t(hass, "more"))}</div>`;
      }
    }

    if (!total && !html.includes('class="warning"')) {
      html += anyRaw
        ? `<div class="empty">${esc(t(hass, "no_match"))}</div>`
        : `<div class="ok"><ha-icon icon="mdi:check-circle"></ha-icon>${esc(c.empty_message || t(hass, "all_ok"))}</div>`;
    }
    if (c.show_paused_labels && paused.size) {
      html += `<div class="paused">${esc(t(hass, "paused"))}: ${[...paused].map(esc).join(", ")}</div>`;
    }

    badges.innerHTML = badgeHtml;
    body.innerHTML = html;

    // hide_if_empty: hide on "nothing to report", but never while the
    // user is typing into the search field (that would hide the field).
    const hide = c.hide_if_empty && !total && !this._query && !html.includes('class="warning"');
    this.toggleAttribute("hidden", Boolean(hide && !this._inEditor()));
  }

  _inEditor() {
    // HA sets `preview` on cards in the card editor and `editMode` while
    // the dashboard is being edited - never hide the card there.
    return Boolean(this.preview || this.editMode);
  }

  _rowAttrs(kind, item) {
    const c = this._config;
    if (c.tap_action === "none") return "";
    return ` class="item clickable" data-kind="${kind}" data-entity="${esc(item.entity_id)}"
      data-unique="${esc(item.unique_id ?? "")}" data-device="${esc(item.device_id ?? "")}"`;
  }

  _field(label, value) {
    return `<div class="row"><b>${esc(label)}:</b> ${value}</div>`;
  }

  _failedRow(a) {
    const c = this._config;
    const hass = this._hass;
    let rows = "";
    for (const f of c.failed_fields) {
      if (f === "entity_id") rows += this._field(t(hass, "f_entity_id"), `<code>${esc(a.entity_id)}</code>`);
      else if (f === "error_step") rows += this._field(t(hass, "f_error_step"), `<code>${esc(a.error_step)}</code>`);
      else if (f === "last_error_time") rows += this._field(t(hass, "f_last_error_time"), formatTime(hass, a.last_error_time, c.time_format));
      else if (f === "error_message") rows += `<div class="row error">${esc(a.error_message)}</div>`;
      else if (f === "consecutive_failures") rows += this._field(t(hass, "f_consecutive_failures"), esc(a.consecutive_failures ?? 1));
    }
    const attrs = this._rowAttrs("failed", a) || ' class="item"';
    const reset = c.show_reset_button
      ? `<button class="reset" data-reset="${esc(a.entity_id)}">${esc(t(hass, "reset"))}</button>`
      : "";
    return `<div${attrs}><div class="main"><div class="name">${esc(a.name)}</div>${rows}</div>${reset}</div>`;
  }

  _linkedRow(e) {
    const c = this._config;
    const hass = this._hass;
    let rows = "";
    for (const f of c.linked_fields) {
      if (f === "entity_id") rows += this._field(t(hass, "f_entity_id"), `<code>${esc(e.entity_id)}</code>`);
      else if (f === "state") rows += this._field(t(hass, "f_state"), esc(e.state));
      else if (f === "unavailable_since") rows += this._field(t(hass, "f_unavailable_since"), formatTime(hass, e.unavailable_since, c.time_format));
      else if (f === "referenced_by") {
        const names = (e.referenced_by_details || []).map((d) => d.name);
        const list = names.length ? names : e.referenced_by || [];
        if (list.length) rows += this._field(t(hass, "f_referenced_by"), list.map(esc).join(", "));
      }
    }
    const attrs = this._rowAttrs("linked", e) || ' class="item"';
    return `<div${attrs}><div class="main"><div class="name">${esc(e.name)}</div>${rows}</div></div>`;
  }

  /* --- interaction ------------------------------------------------ */

  _onClick(ev) {
    const resetBtn = ev.composedPath().find((n) => n.dataset?.reset);
    if (resetBtn) {
      ev.stopPropagation();
      this._hass.callService("automation_monitor", "reset", { entity_id: resetBtn.dataset.reset });
      return;
    }
    const row = ev.composedPath().find((n) => n.dataset?.kind);
    if (!row) return;
    const { kind, entity, unique, device } = row.dataset;
    if (this._config.tap_action === "default") {
      if (kind === "failed" && unique) return this._navigate(`/config/automation/edit/${unique}`);
      if (kind === "linked" && device) return this._navigate(`/config/devices/device/${device}`);
    }
    this.dispatchEvent(
      new CustomEvent("hass-more-info", { detail: { entityId: entity }, bubbles: true, composed: true })
    );
  }

  _navigate(path) {
    history.pushState(null, "", path);
    window.dispatchEvent(new CustomEvent("location-changed", { detail: { replace: false } }));
  }
}

if (!customElements.get("automation-monitor-card")) {
  customElements.define("automation-monitor-card", AutomationMonitorCard);
  window.customCards = window.customCards || [];
  window.customCards.push({
    type: "automation-monitor-card",
    name: "Automation Monitor",
    description: "Failed automations and unavailable linked entities, with filters.",
    preview: true,
    documentationURL: "https://github.com/olli-dot-dev/ha-automation-monitor#dashboard-card",
  });
  console.info(`%c AUTOMATION-MONITOR-CARD %c ${CARD_VERSION} `, "color:#fff;background:#03a9f4", "");
}
