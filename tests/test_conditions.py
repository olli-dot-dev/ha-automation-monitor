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
    assert condition_met("on", LONG_AGO, ["on"], NOW) is True


def test_not_met_when_state_not_allowed():
    assert condition_met("off", LONG_AGO, ["on"], NOW) is False


def test_multiple_allowed_states():
    assert condition_met("home", LONG_AGO, ["on", "home"], NOW) is True


def test_states_are_case_sensitive():
    assert condition_met("On", LONG_AGO, ["on"], NOW) is False


def test_fail_open_for_missing_or_unknown_condition_entity():
    assert condition_met(None, None, ["on"], NOW) is True
    assert condition_met("unavailable", LONG_AGO, ["on"], NOW) is True
    assert condition_met("unknown", LONG_AGO, ["on"], NOW) is True


def test_incomplete_rule_is_a_noop():
    assert condition_met("off", LONG_AGO, [], NOW) is True


def test_grace_period_after_becoming_met():
    just_now = NOW - timedelta(minutes=2)
    assert condition_met("on", just_now, ["on"], NOW, grace_minutes=5) is False
    assert condition_met("on", LONG_AGO, ["on"], NOW, grace_minutes=5) is True
    assert condition_met("on", just_now, ["on"], NOW, grace_minutes=0) is True


def test_grace_period_boundary_counts_as_met():
    exactly = NOW - timedelta(minutes=5)
    assert condition_met("on", exactly, ["on"], NOW, grace_minutes=5) is True


# --- suppressing_labels ------------------------------------------------------

RULES = {
    "presence": {"entity_id": "binary_sensor.home", "states": ["on"]},
    "daytime": {"entity_id": "sun.sun", "states": ["above_horizon"]},
}


def test_no_conditional_labels_means_nothing_suppressed():
    states = {"binary_sensor.home": ("off", LONG_AGO)}
    assert suppressing_labels({"other"}, RULES, states, NOW) == set()


def test_unmet_label_suppresses():
    states = {
        "binary_sensor.home": ("off", LONG_AGO),
        "sun.sun": ("above_horizon", LONG_AGO),
    }
    assert suppressing_labels({"presence", "daytime"}, RULES, states, NOW) == {
        "presence"
    }


def test_all_met_suppresses_nothing():
    states = {
        "binary_sensor.home": ("on", LONG_AGO),
        "sun.sun": ("above_horizon", LONG_AGO),
    }
    assert suppressing_labels({"presence", "daytime"}, RULES, states, NOW) == set()


def test_missing_condition_entity_does_not_suppress():
    assert suppressing_labels({"presence"}, RULES, {}, NOW) == set()


def test_states_given_as_string_in_rule():
    rules = {"presence": {"entity_id": "person.alex", "states": "home, work"}}
    states = {"person.alex": ("work", LONG_AGO)}
    assert suppressing_labels({"presence"}, rules, states, NOW) == set()


# --- condition_entities ------------------------------------------------------


def test_condition_entities_distinct_and_sorted():
    rules = dict(RULES)
    rules["also_presence"] = {"entity_id": "binary_sensor.home", "states": ["on"]}
    rules["broken"] = {"entity_id": None, "states": ["on"]}
    assert condition_entities(rules) == ["binary_sensor.home", "sun.sun"]
