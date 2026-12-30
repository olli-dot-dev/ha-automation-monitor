"""Tests for the pure decision logic behind conditional labels
(CONF_CONDITIONAL_LABELS). No Home Assistant install required - loaded by
file path, same pattern as tests/test_linked_entities.py."""

import importlib.util
import pathlib
from datetime import datetime, timedelta, timezone

_MODULE_PATH = (
    pathlib.Path(__file__).parent.parent
    / "custom_components/automation_monitor/conditions.py"
)
_spec = importlib.util.spec_from_file_location("conditions", _MODULE_PATH)
_conditions = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_conditions)

parse_states = _conditions.parse_states
condition_met = _conditions.condition_met
suppressing_labels = _conditions.suppressing_labels
in_grace_period = _conditions.in_grace_period
condition_transitions = _conditions.condition_transitions
event_transitions = _conditions.event_transitions
condition_entities = _conditions.condition_entities

NOW = datetime(2026, 12, 3, 12, 0, tzinfo=timezone.utc)
LONG_AGO = NOW - timedelta(hours=3)


# --- parse_states ------------------------------------------------------------


def test_parse_states_comma_separated():
    assert parse_states(" on , home,, ") == ["on", "home"]


def test_parse_states_list_and_none():
    assert parse_states(["on", " ", "home "]) == ["on", "home"]
    assert parse_states(None) == []


# --- condition_met -----------------------------------------------------------


def test_met_when_state_allowed():
    assert condition_met("on", ["on"]) is True


def test_not_met_when_state_not_allowed():
    assert condition_met("off", ["on"]) is False


def test_multiple_allowed_states():
    assert condition_met("home", ["on", "home"]) is True


def test_states_are_case_sensitive():
    assert condition_met("On", ["on"]) is False


def test_fail_open_for_missing_or_unknown_condition_entity():
    assert condition_met(None, ["on"]) is True
    assert condition_met("unavailable", ["on"]) is True
    assert condition_met("unknown", ["on"]) is True


def test_incomplete_rule_is_a_noop():
    assert condition_met("off", []) is True


# --- in_grace_period ---------------------------------------------------------


def test_grace_period_after_becoming_met():
    just_now = NOW - timedelta(minutes=2)
    assert in_grace_period(just_now, NOW, grace_minutes=5) is True
    assert in_grace_period(LONG_AGO, NOW, grace_minutes=5) is False
    assert in_grace_period(just_now, NOW, grace_minutes=0) is False


def test_grace_period_boundary_is_over():
    exactly = NOW - timedelta(minutes=5)
    assert in_grace_period(exactly, NOW, grace_minutes=5) is False


def test_no_observed_transition_means_no_grace_period():
    # e.g. right after an HA restart - nothing observed yet
    assert in_grace_period(None, NOW, grace_minutes=5) is False


# --- condition_transitions ---------------------------------------------------

PERSON_RULES = {
    "presence": {"entity_id": "person.alex", "states": ["home", "holiday_home"]},
    "home_only": {"entity_id": "person.alex", "states": ["home"]},
    "daytime": {"entity_id": "sun.sun", "states": ["above_horizon"]},
}


def test_transition_unmet_to_met():
    assert condition_transitions(
        PERSON_RULES, "person.alex", "not_home", "home"
    ) == ({"presence", "home_only"}, set())


def test_transition_met_to_unmet():
    assert condition_transitions(
        PERSON_RULES, "person.alex", "home", "not_home"
    ) == (set(), {"presence", "home_only"})


def test_switch_between_two_allowed_states_is_no_transition():
    # home -> holiday_home: "presence" stays met (no grace restart),
    # "home_only" really does become unmet
    assert condition_transitions(
        PERSON_RULES, "person.alex", "home", "holiday_home"
    ) == (set(), {"home_only"})


def test_fail_open_states_are_no_transition_to_met():
    # unavailable/unknown/missing already count as met
    for old in ("unavailable", "unknown", None):
        assert condition_transitions(
            PERSON_RULES, "person.alex", old, "home"
        ) == (set(), set())


def test_transition_ignores_rules_of_other_entities():
    assert condition_transitions(
        PERSON_RULES, "sun.sun", "below_horizon", "above_horizon"
    ) == ({"daytime"}, set())


# --- event_transitions -------------------------------------------------------


class _State:
    """Stand-in for homeassistant.core.State - only `.state` is read."""

    def __init__(self, state):
        self.state = state


def _event(entity_id, old, new):
    return {
        "entity_id": entity_id,
        "old_state": None if old is None else _State(old),
        "new_state": None if new is None else _State(new),
    }


def test_event_transition_unmet_to_met():
    assert event_transitions(
        PERSON_RULES, _event("person.alex", "not_home", "home")
    ) == ({"presence", "home_only"}, set())


def test_event_attribute_only_change_is_no_transition():
    assert event_transitions(
        PERSON_RULES, _event("person.alex", "home", "home")
    ) == (set(), set())


def test_event_change_within_one_side_is_no_transition():
    # e.g. a frequently changing sensor - must not trigger any work
    rules = {"busy": {"entity_id": "sensor.power", "states": ["0"]}}
    assert event_transitions(rules, _event("sensor.power", "120", "135")) == (
        set(),
        set(),
    )


def test_event_entity_added_or_removed():
    # new_state None (entity removed) counts as missing -> fail-open met
    assert event_transitions(
        PERSON_RULES, _event("person.alex", "not_home", None)
    ) == ({"presence", "home_only"}, set())
    assert event_transitions(
        PERSON_RULES, _event("person.alex", None, "not_home")
    ) == (set(), {"presence", "home_only"})


# --- suppressing_labels ------------------------------------------------------

RULES = {
    "presence": {"entity_id": "binary_sensor.home", "states": ["on"]},
    "daytime": {"entity_id": "sun.sun", "states": ["above_horizon"]},
}


def test_no_conditional_labels_means_nothing_suppressed():
    states = {"binary_sensor.home": "off"}
    assert suppressing_labels({"other"}, RULES, states, NOW) == set()


def test_unmet_label_suppresses():
    states = {"binary_sensor.home": "off", "sun.sun": "above_horizon"}
    assert suppressing_labels({"presence", "daytime"}, RULES, states, NOW) == {
        "presence"
    }


def test_all_met_suppresses_nothing():
    states = {"binary_sensor.home": "on", "sun.sun": "above_horizon"}
    assert suppressing_labels({"presence", "daytime"}, RULES, states, NOW) == set()


def test_missing_condition_entity_does_not_suppress():
    assert suppressing_labels({"presence"}, RULES, {}, NOW) == set()


def test_states_given_as_string_in_rule():
    rules = {"presence": {"entity_id": "person.alex", "states": "home, work"}}
    states = {"person.alex": "work"}
    assert suppressing_labels({"presence"}, rules, states, NOW) == set()


def test_met_label_in_grace_period_suppresses():
    states = {"binary_sensor.home": "on", "sun.sun": "above_horizon"}
    met_since = {"presence": NOW - timedelta(minutes=2)}
    assert suppressing_labels(
        {"presence", "daytime"}, RULES, states, NOW, 5, met_since
    ) == {"presence"}


def test_met_label_without_observed_transition_not_in_grace():
    states = {"binary_sensor.home": "on"}
    assert suppressing_labels({"presence"}, RULES, states, NOW, 5, {}) == set()


# --- condition_entities ------------------------------------------------------


def test_condition_entities_distinct_and_sorted():
    rules = dict(RULES)
    rules["also_presence"] = {"entity_id": "binary_sensor.home", "states": ["on"]}
    rules["broken"] = {"entity_id": None, "states": ["on"]}
    assert condition_entities(rules) == ["binary_sensor.home", "sun.sun"]


# --- paused_labels / grace_ends_at -------------------------------------------

paused_labels = _conditions.paused_labels
grace_ends_at = _conditions.grace_ends_at


def test_paused_labels_lists_unmet_and_grace_labels_sorted():
    states = {"binary_sensor.home": "off", "sun.sun": "above_horizon"}
    met_since = {"daytime": NOW - timedelta(minutes=1)}
    assert paused_labels(RULES, states, NOW) == ["presence"]
    assert paused_labels(RULES, states, NOW, 5, met_since) == [
        "daytime",
        "presence",
    ]


def test_paused_labels_empty_when_all_met_or_fail_open():
    states = {"binary_sensor.home": "on", "sun.sun": "above_horizon"}
    assert paused_labels(RULES, states, NOW) == []
    assert paused_labels(RULES, {}, NOW) == []
    assert paused_labels({}, {}, NOW) == []


def test_paused_labels_no_grace_without_observed_transition():
    states = {"binary_sensor.home": "on", "sun.sun": "above_horizon"}
    assert paused_labels(RULES, states, NOW, 5, {}) == []


def test_grace_ends_at_earliest_pending_grace():
    states = {"binary_sensor.home": "on", "sun.sun": "above_horizon"}
    met_since = {
        "presence": NOW - timedelta(minutes=1),
        "daytime": NOW - timedelta(minutes=3),
    }
    assert grace_ends_at(RULES, states, NOW, 5, met_since) == NOW + timedelta(
        minutes=2
    )


def test_grace_ends_at_none_without_pending_grace():
    states = {"binary_sensor.home": "off", "sun.sun": "above_horizon"}
    met_since = {
        "presence": NOW - timedelta(minutes=1),  # unmet again
        "daytime": LONG_AGO,  # grace long over
        "deleted_label": NOW,  # no rule anymore
    }
    assert grace_ends_at(RULES, states, NOW, 5, met_since) is None
    assert grace_ends_at(RULES, states, NOW, 0, met_since) is None
    assert grace_ends_at(RULES, states, NOW, 5, None) is None
