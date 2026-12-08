from pathlib import Path

import pytest

from tool_agent.core import BoundedAgent, ToolError, ToolRegistry, default_registry, safe_calculate


def test_safe_calculator_arithmetic():
    assert safe_calculate("(12 + 6) * 4") == 72


@pytest.mark.parametrize("expression", ["__import__('os').system('echo bad')", "open('x')", "x + 1", "1 / 0"])
def test_calculator_rejects_non_arithmetic(expression):
    with pytest.raises(ToolError): safe_calculate(expression)


def test_unknown_tool_is_blocked():
    with pytest.raises(ToolError): default_registry(Path("." )).execute("shell", {"cmd":"whoami"})


def test_agent_step_limit():
    registry = ToolRegistry(); registry.register("echo", lambda args: str(args["text"]))
    result = BoundedAgent(registry, max_steps=1).run([("echo", {"text":"a"}), ("echo", {"text":"b"})])
    assert result.status == "step_limit_reached"
    assert result.steps == 1


def test_demo_planner_understands_times_word():
    from tool_agent.cli import demo_actions
    actions = demo_actions("Calculate 18 times 4.")
    assert actions == [("calculator", {"expression": "18 * 4"})]
