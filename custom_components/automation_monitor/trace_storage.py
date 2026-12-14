"""Reading the latest run out of Home Assistant's stored traces.

Dependency-free on purpose (testable without Home Assistant installed).
HA's per-automation trace storage in hass.data[DATA_TRACE] is internal
and has changed shape across versions:

- before TraceBuckets: an insertion-ordered dict of run_id -> trace,
  newest last;
- TraceBuckets with `.runs` / `.not_triggered` (2026.x): all_traces()
  yields runs in insertion order, then not-triggered traces;
- TraceBuckets with one bucket per outcome (2027.1+,
  home-assistant/core#179608): `.runs` is gone, all_traces() yields runs
  sorted by start time, then not-triggered traces.

In every layout the current run is the last trace without
`not_triggered` set.
"""

from __future__ import annotations

from typing import Any


def latest_run_trace(stored: Any) -> Any | None:
    """Return the most recent actual run (not a not-triggered trace) from
    one automation's entry in hass.data[DATA_TRACE], or None if there is
    none.
    """
    if stored is None:
        return None
    if hasattr(stored, "all_traces"):
        traces = stored.all_traces()
    else:
        traces = stored.values()
    last = None
    for trace in traces:
        if not getattr(trace, "not_triggered", False):
            last = trace
    return last
