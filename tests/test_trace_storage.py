"""Tests for latest_run_trace() across HA's trace storage layouts. No Home
Assistant install required (module loaded by file path, see
tests/test_classification.py for the pattern).
"""

import importlib.util
import pathlib
from collections import OrderedDict
from datetime import datetime, timedelta

_MODULE_PATH = (
    pathlib.Path(__file__).parent.parent
    / "custom_components/automation_monitor/trace_storage.py"
)
_spec = importlib.util.spec_from_file_location("trace_storage", _MODULE_PATH)
_trace_storage = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_trace_storage)

latest_run_trace = _trace_storage.latest_run_trace

_T0 = datetime(2026, 12, 14, 12, 0, 0)


class FakeTrace:
    def __init__(self, run_id, minute, not_triggered=False):
        self.run_id = run_id
        self.timestamp_start = _T0 + timedelta(minutes=minute)
        self.not_triggered = not_triggered


def _by_id(*traces):
    return OrderedDict((t.run_id, t) for t in traces)


class Buckets2026:
    """TraceBuckets as of HA 2026.x: .runs and .not_triggered."""

    def __init__(self, runs, not_triggered):
        self.runs = _by_id(*runs)
        self.not_triggered = _by_id(*not_triggered)

    def all_traces(self):
        yield from self.runs.values()
        yield from self.not_triggered.values()


class Buckets2027:
    """TraceBuckets as of HA 2027.1 (core#179608): one bucket per outcome,
    no .runs; all_traces() sorts runs by start time."""

    def __init__(self, buckets):
        self.buckets = {key: _by_id(*traces) for key, traces in buckets.items()}
        self.buckets.setdefault("not_triggered", OrderedDict())

    def all_traces(self):
        runs = (
            trace
            for key, bucket in self.buckets.items()
            if key != "not_triggered"
            for trace in bucket.values()
        )
        yield from sorted(runs, key=lambda t: t.timestamp_start)
        yield from self.buckets["not_triggered"].values()


def test_none_and_empty():
    assert latest_run_trace(None) is None
    assert latest_run_trace(OrderedDict()) is None
    assert latest_run_trace(Buckets2026([], [])) is None
    assert latest_run_trace(Buckets2027({})) is None


def test_plain_dict_layout_takes_newest_entry():
    stored = _by_id(FakeTrace("a", 0), FakeTrace("b", 1))
    assert latest_run_trace(stored).run_id == "b"


def test_2026_layout_ignores_not_triggered():
    stored = Buckets2026(
        runs=[FakeTrace("a", 0), FakeTrace("b", 1)],
        not_triggered=[FakeTrace("n", 5, not_triggered=True)],
    )
    assert latest_run_trace(stored).run_id == "b"


def test_2026_layout_only_not_triggered():
    stored = Buckets2026(runs=[], not_triggered=[FakeTrace("n", 5, True)])
    assert latest_run_trace(stored) is None


def test_2027_layout_picks_latest_start_across_buckets():
    stored = Buckets2027(
        {
            "error": [FakeTrace("err", 3)],
            "finished": [FakeTrace("ok1", 0), FakeTrace("ok2", 2)],
            "running": [FakeTrace("run", 4)],
            "not_triggered": [FakeTrace("n", 9, not_triggered=True)],
        }
    )
    assert latest_run_trace(stored).run_id == "run"


def test_2027_layout_error_newer_than_finished():
    stored = Buckets2027(
        {
            "finished": [FakeTrace("ok", 0)],
            "error": [FakeTrace("err", 1)],
        }
    )
    assert latest_run_trace(stored).run_id == "err"
    assert not hasattr(stored, "runs")
