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


def condition_met(state: str | None, allowed_states: Iterable[str]) -> bool:
    """Whether one rule's condition is currently met, purely from the
    condition entity's state.

    - `state` None (entity missing) or `unavailable`/`unknown`: met
      (fail-open). A broken presence sensor must not silently switch
      monitoring off for good - the cost of that (real failures going
      unnoticed) is worse than the cost of an occasional false alarm.
    - No allowed states configured: met (an incomplete rule is a no-op
      instead of disabling monitoring).
    - State in `allowed_states`: met.
    - Otherwise: not met.

    The grace period is deliberately *not* part of this - it depends on
    when the condition last went from unmet to met, which a state's
    `last_changed` can't tell (see in_grace_period / condition_transitions).
    """
    allowed = set(allowed_states)
    if state is None or state in _UNKNOWN_STATES or not allowed:
        return True
    return state in allowed


def in_grace_period(
    met_since: datetime | None, now: datetime, grace_minutes: float = 0
) -> bool:
    """Whether a condition that went from unmet to met at `met_since` is
    still inside its grace period - gives devices that were powered off
    while the condition was unmet (e.g. a HomePod on a switched outlet)
    time to boot before their automations count again. `met_since` None
    means no such transition has been observed (since setup), so no
    grace period applies - in particular not after an HA restart or a
    switch between two allowed states."""
    if not grace_minutes or met_since is None:
        return False
    return now - met_since < timedelta(minutes=grace_minutes)


def condition_transitions(
    rules: Mapping[str, Mapping[str, Any]],
    entity_id: str,
    old_state: str | None,
    new_state: str | None,
) -> tuple[set[str], set[str]]:
    """For one state change of condition entity `entity_id`, which rules
    (label_ids) went from unmet to met, and which from met to unmet.
    A change between two states that are both met (e.g. person `home` ->
    `holiday_home`, both allowed, or `unavailable` -> `on` via fail-open)
    or both unmet is neither - that's what keeps the grace period from
    restarting when nothing about the condition actually changed."""
    became_met: set[str] = set()
    became_unmet: set[str] = set()
    for label, rule in rules.items():
        if not isinstance(rule, Mapping) or rule.get(RULE_ENTITY_ID) != entity_id:
            continue
        allowed = parse_states(rule.get(RULE_STATES))
        was_met = condition_met(old_state, allowed)
        is_met = condition_met(new_state, allowed)
        if is_met and not was_met:
            became_met.add(label)
        elif was_met and not is_met:
            became_unmet.add(label)
    return became_met, became_unmet


def event_transitions(
    rules: Mapping[str, Mapping[str, Any]], event_data: Mapping[str, Any]
) -> tuple[set[str], set[str]]:
    """condition_transitions for one `state_changed` event's data
    (`entity_id`, `old_state`/`new_state` - State objects or None, read
    via their `.state`). Shared by both coordinators' condition-entity
    listeners. Returns two empty sets for anything that isn't a real
    transition of at least one rule - attribute-only changes, a switch
    between two allowed (or two disallowed) states, a frequently
    changing sensor wobbling within one side - so callers can return
    early instead of doing any work (in particular, the linked-entities
    coordinator would otherwise rebuild its whole reference map on
    every state change of the condition entity)."""
    old_state = event_data.get("old_state")
    new_state = event_data.get("new_state")
    old = getattr(old_state, "state", None)
    new = getattr(new_state, "state", None)
    if old == new:
        return set(), set()
    return condition_transitions(rules, event_data.get("entity_id"), old, new)


def suppressing_labels(
    labels: Iterable[str],
    rules: Mapping[str, Mapping[str, Any]],
    states: Mapping[str, str | None],
    now: datetime,
    grace_minutes: float = 0,
    met_since: Mapping[str, datetime] | None = None,
) -> set[str]:
    """Which of `labels` currently suppress monitoring - i.e. carry a
    rule whose condition is not met, or was met again (unmet -> met,
    see condition_transitions) less than `grace_minutes` ago.
    `states` maps condition entity_id -> state, missing entities simply
    absent. `met_since` maps label_id -> time of its last unmet -> met
    transition. An object carrying several conditional labels is
    suppressed as soon as *any* one of them is unmet (each label is an
    independent "only check while ..." restriction, so all of them have
    to hold)."""
    met_since = met_since or {}
    suppressed: set[str] = set()
    for label in labels:
        rule = rules.get(label)
        if not rule:
            continue
        state = states.get(rule.get(RULE_ENTITY_ID))
        if not condition_met(state, parse_states(rule.get(RULE_STATES))):
            suppressed.add(label)
        elif in_grace_period(met_since.get(label), now, grace_minutes):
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


def paused_labels(
    rules: Mapping[str, Mapping[str, Any]],
    states: Mapping[str, str | None],
    now: datetime,
    grace_minutes: float = 0,
    met_since: Mapping[str, datetime] | None = None,
) -> list[str]:
    """Every configured conditional label whose condition is currently
    not met, or still inside its grace period - i.e. the labels
    monitoring is paused for right now, sorted. Exposed as the sensors'
    `paused_labels` attribute, so "0 failures" can be told apart from
    "0 failures because part of the house isn't being checked".
    Contributed by @faraww."""
    return sorted(
        suppressing_labels(rules, rules, states, now, grace_minutes, met_since)
    )


def grace_ends_at(
    rules: Mapping[str, Mapping[str, Any]],
    states: Mapping[str, str | None],
    now: datetime,
    grace_minutes: float = 0,
    met_since: Mapping[str, datetime] | None = None,
) -> datetime | None:
    """Earliest future moment at which a label currently held back only
    by its grace period counts as met again - None if there is none.
    Lets the caller schedule exactly one refresh for when monitoring
    resumes, since no state change marks that moment. Based on the
    observed unmet -> met transition (`met_since`), same as
    in_grace_period - never on the condition entity's last_changed."""
    if not grace_minutes or not met_since:
        return None
    grace = timedelta(minutes=grace_minutes)
    ends: list[datetime] = []
    for label, since in met_since.items():
        rule = rules.get(label)
        if not isinstance(rule, Mapping):
            continue
        state = states.get(rule.get(RULE_ENTITY_ID))
        if not condition_met(state, parse_states(rule.get(RULE_STATES))):
            continue  # unmet: paused until a state change, not a timer
        end = since + grace
        if end > now:
            ends.append(end)
    return min(ends, default=None)
