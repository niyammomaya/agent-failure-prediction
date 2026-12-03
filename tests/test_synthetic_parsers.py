"""Original synthetic inputs; no upstream trace content."""
import json
import pytest
from atm.parsers import PARSERS

@pytest.mark.parametrize("framework,payload,command", [
    ("SWE-agent", {"environment":"synthetic-task", "info":{"exit_status":"submitted"}, "trajectory":[{"action":"cat demo.py", "observation":"example", "response":"inspect"}]}, "cat demo.py"),
    ("mini-SWE-agent", {"instance_id":"synthetic-task", "info":{"exit_status":"submitted"}, "messages":[{"role":"assistant","content":"```bash\nls\n```"},{"role":"user","content":"<returncode>0</returncode><output>demo.py</output>"}]}, "ls"),
    ("OpenHands", [{"role":"assistant","content":"Inspect files", "tool_calls":[{"id":"synthetic-call","function":{"name":"execute_bash","arguments":"{\"command\": \"ls\"}"}}]},{"role":"tool","tool_call_id":"synthetic-call","content":"demo.py"}], "ls"),
])
def test_synthetic_native_parse(tmp_path, framework, payload, command):
    path = tmp_path / "trace.json"
    path.write_text(json.dumps(payload))
    trajectory = PARSERS[framework](path, "synthetic-task")
    assert len(trajectory.steps) == 1
    assert trajectory.steps[0].raw_command == command
