"""Label-based exclusion check, shared by both coordinators.

HA-touching (needs entity_registry/device_registry) - unlike
classification.py/linked_entities.py/issues.py, not unit-tested
directly here, same category as coordinator.py/
linked_entities_coordinator.py (verify live instead).

Labels are HA's own cross-cutting tagging feature (Settings -> Areas,
labels & zones -> Labels), assignable to entities and devices
independently of domain/integration. Picked via a LabelSelector in the
options flow (see config_flow.py, CONF_EXCLUDED_LABELS in const.py) - a
user labels whatever they want excluded instead of hand-picking
entity_ids.
"""

from __future__ import annotations

from datetime import datetime
from typing import Any, Mapping

from homeassistant.core import HomeAssistant
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers import label_registry as lr
from homeassistant.util import dt as dt_util

from .conditions import condition_entities, paused_labels, suppressing_labels


def entity_has_excluded_label(
    hass: HomeAssistant, entity_id: str, excluded_labels: set[str]
) -> bool:
    """True if `entity_id` itself, or the device it belongs to, carries
    any of `excluded_labels`. Both are checked - a label put on a device
    (e.g. "seasonal") should exclude all of that device's entities, not
    just ones labeled individually. `entity_id` may be an automation
    (checked by coordinator.py) or any referenced entity (checked by
    linked_entities_coordinator.py) - same check either way."""
    if not excluded_labels:
        return False
    return bool(entity_labels(hass, entity_id) & excluded_labels)


def entity_labels(hass: HomeAssistant, entity_id: str) -> set[str]:
    """All labels on `entity_id` itself plus on the device it belongs
    to - see entity_has_excluded_label for why both count. Empty set for
    an entity that isn't in the registry."""
    ent_reg = er.async_get(hass)
    entry = ent_reg.async_get(entity_id)
    if entry is None:
        return set()

    labels = set(entry.labels)
    if entry.device_id:
        device = dr.async_get(hass).async_get(entry.device_id)
        if device is not None:
            labels |= set(device.labels)
    return labels


def condition_states(
    hass: HomeAssistant, rules: Mapping[str, Mapping[str, Any]]
) -> dict[str, str | None]:
    """Current state of every condition entity used by
    `rules` (CONF_CONDITIONAL_LABELS) - read once per check, so a whole
    rebuild sees one consistent snapshot instead of re-reading per
    referenced entity."""
    result: dict[str, str | None] = {}
    for cond_entity_id in condition_entities(rules):
        state = hass.states.get(cond_entity_id)
        if state is not None:
            result[cond_entity_id] = state.state
    return result


def entity_suppressed_by_conditions(
    hass: HomeAssistant,
    entity_id: str,
    rules: Mapping[str, Mapping[str, Any]],
    *,
    grace_minutes: float = 0,
    met_since: Mapping[str, datetime] | None = None,
    states: Mapping[str, str | None] | None = None,
    now: datetime | None = None,
) -> bool:
    """True if `entity_id` (or its device) carries a conditional label
    whose condition is currently NOT met - i.e. it must not be checked
    right now, or was met again less than `grace_minutes` ago. `met_since`
    (label_id -> time of its last unmet -> met transition) is tracked by
    the caller, see AutomationMonitorCoordinator._handle_condition_change.
    See CONF_CONDITIONAL_LABELS in const.py / conditions.py.
    `states`/`now` can be passed in to share one snapshot across many
    calls (see linked_entities_coordinator.py)."""
    if not rules:
        return False
    labels = entity_labels(hass, entity_id) & set(rules)
    if not labels:
        return False
    if states is None:
        states = condition_states(hass, rules)
    return bool(
        suppressing_labels(
            labels,
            rules,
            states,
            now or dt_util.utcnow(),
            grace_minutes,
            met_since,
        )
    )


def paused_label_names(
    hass: HomeAssistant,
    rules: Mapping[str, Mapping[str, Any]],
    *,
    grace_minutes: float = 0,
    met_since: Mapping[str, datetime] | None = None,
) -> list[str]:
    """Display names of the conditional labels monitoring is currently
    paused for (see conditions.paused_labels) - the sensors'
    `paused_labels` attribute. Falls back to the label_id for a label
    that was deleted from HA but is still in the options."""
    if not rules:
        return []
    label_reg = lr.async_get(hass)
    names = []
    for label_id in paused_labels(
        rules,
        condition_states(hass, rules),
        dt_util.utcnow(),
        grace_minutes,
        met_since,
    ):
        label = label_reg.async_get_label(label_id)
        names.append(label.name if label else label_id)
    return names
