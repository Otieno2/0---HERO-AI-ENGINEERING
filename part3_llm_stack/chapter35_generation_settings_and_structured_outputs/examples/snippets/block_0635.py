# genlab/generate.py
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Result:
    text: str
    steps: int
    forced_steps: int
    dead_end: bool
    stopped_by: str          # "complete" | "max_tokens" | "stop" | "dead_end"


def generate(model, decoder, *, seed: str, grammar=None, rng, max_steps: int = 400) -> Result:
    out = list(seed)
    forced = 0
    for step in range(max_steps):
        context = "".join(out)
        if grammar and grammar.complete(context):
            return Result(context, step, forced, False, "complete")

        dist = model.dist(context)
        if grammar:
            dist = {k: v for k, v in dist.items() if grammar.legal(context + k)}
        if not dist:
            return Result(context, step, forced, True, "dead_end")

        dist = decoder.truncate(dist, context)
        if not dist:
            return Result(context, step, forced, True, "dead_end")
        if len(dist) == 1:
            forced += 1

        choice = decoder.sample(dist, rng)
        out.append(choice)
        if decoder.stop and context.endswith(decoder.stop):
            return Result(context[:-len(decoder.stop)], step + 1, forced, False, "stop")

    return Result("".join(out), max_steps, forced, False, "max_tokens")
