"""GitHub rejects a workflow file that does not parse, silently dropping its schedule and dispatch."""
from pathlib import Path

import yaml

WORKFLOWS = Path(__file__).resolve().parents[1] / ".github/workflows"


def test_workflows_parse_and_refresh_alarm_is_last():
    for f in sorted(WORKFLOWS.glob("*.yml")):
        assert "jobs" in yaml.safe_load(f.read_text()), f.name
    steps = yaml.safe_load((WORKFLOWS / "refresh.yml").read_text())["jobs"]["refresh"]["steps"]
    assert steps[-1]["name"].startswith("Fail if a source is past its freshness SLA")
    assert "stale_sources" in steps[-1]["run"]


def test_refresh_saves_cache_before_the_alarm():
    # actions/cache's post step skips its save when the job fails, and the alarm fails the job by design
    steps = yaml.safe_load((WORKFLOWS / "refresh.yml").read_text())["jobs"]["refresh"]["steps"]
    uses = [s.get("uses", "") for s in steps]
    restore = next(s for s in steps if s.get("uses", "").startswith("actions/cache/restore@"))
    save_i = next(i for i, u in enumerate(uses) if u.startswith("actions/cache/save@"))
    make_i = next(i for i, s in enumerate(steps) if s.get("run") == "make all")
    assert not any(u.startswith("actions/cache@") for u in uses)
    assert make_i < save_i < len(steps) - 1
    assert steps[save_i]["with"]["key"] == restore["with"]["key"]
    assert steps[save_i]["with"]["path"] == restore["with"]["path"]
