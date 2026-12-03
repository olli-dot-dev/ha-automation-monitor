"""Pure decision logic for conditional labels (CONF_CONDITIONAL_LABELS).

A conditional label ties one of HA's own labels to a condition entity
and a set of states, e.g. label "presence_dependent" -> monitored only
while `binary_sensor.home_occupied` is `on`. Whenever the condition is
not met, every automation/entity/device carrying that label is treated
as if it were excluded (see const.py for the full semantics).

No Home Assistant imports - unit-tested directly, same as
linked_entities.py/classification.py. The HA-touching half (reading
labels from the registries, reading the condition entity's state) lives
in labels.py.
"""

from __future__ import annotations

from datetime import datetime, timedelta
from typing import Any, Iterable, Mapping

# Keys inside one rule dict - {label_id: {RULE_ENTITY_ID: ..., RULE_STATES: [...]}}
RULE_ENTITY_ID = "entity_id"
RULE_STATES = "states"

# A condition entity in one of these states (or missing entirely) can't
# tell us anything about presence - see condition_met for why that
# counts as "met" (fail-open).
_UNKNOWN_STATES = frozenset({"unavailable", "unknown"})


def parse_states(text: str | Iterable[str] | None) -> list[str]:
    """Normalise the user's state input into a list of raw state
    strings. Accepts a comma-separated string ("on, home") or an
    iterable of strings; blanks are dropped, order and case preserved
    (HA states are case-sensitive: `on`, `home`, `not_home`)."""
    if text is None:
        return []
    items = text.split(",") if isinstance(text, str) else list(text)
    return [item.strip() for item in items if isinstance(item, str) and item.strip()]


def condition_met(
    state: str | None,
    last_changed: datetime | None,
    allowed_states: Iterable[str],
    now: datetime,
    grace_minutes: float = 0,
) -> bool:
    """Whether one rule's condition currently counts as met.

    - `state` None (entity missing) or `unavailable`/`unknown`: met
      (fail-open). A broken presence sensor must not silently switch
      monitoring off for good - the cost of that (real failures going
      unnoticed) is worse than the cost of an occasional false alarm.
    - No allowed states configured: met (an incomplete rule is a no-op
      instead of disabling monitoring).
    - State in `allowed_states`: met, unless it only *became* met less
      than `grace_minutes` ago - gives devices that were powered off
      while the condition was unmet (e.g. a HomePod on a switched
      outlet) time to boot before their automations count again.
    - Otherwise: not met.
    """
    allowed = set(allowed_states)
    if state is None or state in _UNKNOWN_STATES or not allowed:
        return True
    if state not in allowed:
        return False
    if grace_minutes and last_changed is not None:
        return now - last_changed >= timedelta(minutes=grace_minutes)
    return True


def suppressing_labels(
    labels: Iterable[str],
    rules: Mapping[str, Mapping[str, Any]],
    states: Mapping[str, tuple[str | None, datetime | None]],
    now: datetime,
    grace_minutes: float = 0,
) -> set[str]:
    """Which of `labels` currently suppress monitoring - i.e. carry a
    rule whose condition is not met. `states` maps condition entity_id
    -> (state, last_changed), missing entities simply absent. An object
    carrying several conditional labels is suppressed as soon as *any*
    one of them is unmet (each label is an independent "only check
    while ..." restriction, so all of them have to hold)."""
    suppressed: set[str] = set()
    for label in labels:
        rule = rules.get(label)
        if not rule:
            continue
        state, last_changed = states.get(rule.get(RULE_ENTITY_ID), (None, None))
        if not condition_met(
            state,
            last_changed,
            parse_states(rule.get(RULE_STATES)),
            now,
            grace_minutes,
        ):
            suppressed.add(label)
    return suppressed


def condition_entities(rules: Mapping[str, Mapping[str, Any]]) -> list[str]:
    """Every distinct condition entity_id referenced by `rules`, sorted
    (stable subscription lists)."""
    return sorted(
        {
            rule[RULE_ENTITY_ID]
            for rule in rules.values()
            if isinstance(rule, Mapping) and rule.get(RULE_ENTITY_ID)
        }
    )
