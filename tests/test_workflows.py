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
