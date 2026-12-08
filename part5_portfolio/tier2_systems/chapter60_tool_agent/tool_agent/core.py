from __future__ import annotations

import ast
import hashlib
import json
import operator
from dataclasses import dataclass
from pathlib import Path
from typing import Callable


class ToolError(ValueError):
    pass


def safe_calculate(expression: str) -> float | int:
    """Evaluate arithmetic syntax only; names, attributes and function calls are forbidden."""
    if len(expression) > 200:
        raise ToolError("Expression is too long")
    try:
        tree = ast.parse(expression, mode="eval")
    except SyntaxError as exc:
        raise ToolError("Invalid arithmetic expression") from exc
    allowed_ops = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
                   ast.Div: operator.truediv, ast.FloorDiv: operator.floordiv,
                   ast.Mod: operator.mod, ast.Pow: operator.pow}
    unary_ops = {ast.UAdd: operator.pos, ast.USub: operator.neg}

    def visit(node):
        if isinstance(node, ast.Expression): return visit(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            if abs(node.value) > 10**12: raise ToolError("Number is outside the allowed range")
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in allowed_ops:
            left, right = visit(node.left), visit(node.right)
            if isinstance(node.op, ast.Pow) and abs(right) > 8: raise ToolError("Exponent is too large")
            result = allowed_ops[type(node.op)](left, right)
            if abs(result) > 10**12: raise ToolError("Result is outside the allowed range")
            return result
        if isinstance(node, ast.UnaryOp) and type(node.op) in unary_ops:
            return unary_ops[type(node.op)](visit(node.operand))
        raise ToolError(f"Unsupported expression element: {type(node).__name__}")

    try:
        return visit(tree)
    except ZeroDivisionError as exc:
        raise ToolError("Division by zero") from exc


@dataclass(frozen=True)
class ToolResult:
    name: str
    output: str


class ToolRegistry:
    def __init__(self):
        self._tools: dict[str, Callable[[dict], str]] = {}

    def register(self, name: str, function: Callable[[dict], str]):
        if not name.isidentifier() or name in self._tools:
            raise ValueError("Tool name must be a unique identifier")
        self._tools[name] = function

    @property
    def names(self):
        return tuple(sorted(self._tools))

    def execute(self, tool_name: str, arguments: dict) -> ToolResult:
        if tool_name not in self._tools:
            raise ToolError(f"Tool is not allowed: {tool_name}")
        if not isinstance(arguments, dict):
            raise ToolError("Tool arguments must be an object")
        return ToolResult(tool_name, self._tools[tool_name](arguments))


def search_notes(query: str, folder: Path) -> str:
    terms = {x.casefold() for x in query.split() if len(x) > 2}
    hits = []
    for path in sorted(folder.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        score = sum(1 for term in terms if term in text.casefold())
        if score:
            hits.append((score, path.name, " ".join(text.split())[:320]))
    hits.sort(reverse=True)
    return json.dumps([{"file": name, "score": score, "excerpt": excerpt} for score, name, excerpt in hits[:3]])


def default_registry(notes_dir: Path) -> ToolRegistry:
    registry = ToolRegistry()
    registry.register("calculator", lambda args: str(safe_calculate(str(args.get("expression", "")))))
    registry.register("search_notes", lambda args: search_notes(str(args.get("query", "")), notes_dir))
    return registry


@dataclass
class AgentResult:
    status: str
    answer: str
    steps: int
    audit_hash: str
    tool_results: list[dict]


class BoundedAgent:
    def __init__(self, registry: ToolRegistry, max_steps: int = 4):
        if max_steps < 1 or max_steps > 12:
            raise ValueError("max_steps must be between 1 and 12")
        self.registry = registry
        self.max_steps = max_steps

    def run(self, actions: list[tuple[str, dict]]) -> AgentResult:
        history = []
        digest = "0" * 64
        for step, (name, arguments) in enumerate(actions[:self.max_steps], 1):
            result = self.registry.execute(name, arguments)
            record = {"step": step, "tool": result.name, "output": result.output}
            history.append(record)
            digest = hashlib.sha256((digest + json.dumps(record, sort_keys=True)).encode()).hexdigest()
        status = "completed" if len(actions) <= self.max_steps else "step_limit_reached"
        answer = "\n".join(f"{item['tool']}: {item['output']}" for item in history) or "No tool was called."
        return AgentResult(status, answer, len(history), digest, history)
