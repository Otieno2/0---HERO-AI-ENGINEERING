from dataclasses import dataclass, field
import re
from typing import Callable


@dataclass(frozen=True)
class Passage:
    label: str
    text: str


@dataclass
class RunState:
    question: str
    passages: list[Passage] = field(default_factory=list)
    answer: str = ""
    status: str = "started"
    current_stage: str = "received"
    trace: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


def run_question(
    question: str,
    retrieve: Callable[[str], list[Passage]],
    generate: Callable[[str, list[Passage]], str],
) -> RunState:
    state = RunState(question=question)
    state.trace.append("received")

    if not question.strip():
        state.status = "invalid_input"
        state.current_stage = "stopped"
        state.warnings.append("Question is empty.")
        return state

    state.current_stage = "retrieving"
    state.trace.append("retrieving")
    state.passages = retrieve(question)

    if not state.passages:
        state.status = "abstained"
        state.answer = "The available documents do not provide enough evidence."
        state.current_stage = "stopped"
        state.trace.append("no_evidence")
        return state

    state.current_stage = "generating"
    state.trace.append("generating")
    state.answer = generate(question, state.passages)

    allowed = {passage.label for passage in state.passages}
    used = set(re.findall(r"\[(S\d+)\]", state.answer))
    unknown = sorted(used - allowed)

    if unknown:
        state.status = "needs_review"
        state.warnings.extend(
            f"Unknown citation label: [{label}]" for label in unknown
        )
    else:
        state.status = "completed"

    state.current_stage = "finished"
    state.trace.append("finished")
    return state


def demo_retrieve(question: str) -> list[Passage]:
    if "deadline" in question.lower():
        return [Passage("S1", "A standard claim is due within 30 days.")]
    return []


def demo_generate(question: str, passages: list[Passage]) -> str:
    return "A standard claim is due within 30 days [S1]."


if __name__ == "__main__":
    result = run_question(
        "What is the deadline?",
        demo_retrieve,
        demo_generate,
    )
    print("status:", result.status)
    print("answer:", result.answer)
    print("trace:", " -> ".join(result.trace))
