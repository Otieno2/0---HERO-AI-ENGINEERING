"""logicbench.py — compose hand-wired networks and verify them."""
from __future__ import annotations

import itertools
from dataclasses import dataclass


@dataclass(frozen=True)
class Layer:
    """rows of (weights..., bias) — one row per unit."""
    rows: tuple[tuple[float, ...], ...]

    def forward(self, inputs: tuple[float, ...]) -> tuple[int, ...]:
        out = []
        for row in self.rows:
            weights, bias = row[:-1], row[-1]
            if len(weights) != len(inputs):
                raise ValueError(f"unit expects {len(weights)} inputs, got {len(inputs)}")
            out.append(1 if sum(w * x for w, x in zip(weights, inputs)) + bias >= 0 else 0)
        return tuple(out)


@dataclass(frozen=True)
class Network:
    layers: tuple[Layer, ...]

    def forward(self, inputs: tuple[float, ...]) -> tuple[int, ...]:
        values = inputs
        for layer in self.layers:
            values = layer.forward(values)
        return values

    @property
    def n_params(self) -> int:
        return sum(len(r) for layer in self.layers for r in layer.rows)


XOR = Network((
    Layer(((1, 1, -1.5), (1, 1, -0.5))),      # AND, OR
    Layer(((1, -1, -0.5),)),                  # or - and
))

HALF_ADDER = Network((
    Layer(((1, 1, -1.5), (1, 1, -0.5))),      # AND, OR
    Layer(((1, -1, -0.5), (1, 1, -1.5))),     # sum = xor, carry = and
))


def verify(net: Network, expected: dict[tuple[int, ...], tuple[int, ...]]) -> bool:
    ok = True
    for inputs, want in expected.items():
        got = net.forward(inputs)
        if got != want:
            ok = False
            print(f"  FAIL {inputs}: want {want}, got {got}")
    return ok


if __name__ == "__main__":
    xor_truth = {(0, 0): (0,), (0, 1): (1,), (1, 0): (1,), (1, 1): (0,)}
    adder_truth = {
        (0, 0): (0, 0), (0, 1): (1, 0), (1, 0): (1, 0), (1, 1): (0, 1),
    }
    print("XOR params:", XOR.n_params, "correct:", verify(XOR, xor_truth))
    print("half adder params:", HALF_ADDER.n_params, "correct:", verify(HALF_ADDER, adder_truth))
