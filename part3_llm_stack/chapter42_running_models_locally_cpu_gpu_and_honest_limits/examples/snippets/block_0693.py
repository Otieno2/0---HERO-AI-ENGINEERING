from dataclasses import dataclass


BYTES_PER_GIB = 1024 ** 3


@dataclass(frozen=True)
class ModelPlan:
    name: str
    parameters_billion: float
    bits_per_weight: int
    overhead_factor: float = 1.25


def estimate_weight_bytes(plan: ModelPlan) -> float:
    if plan.parameters_billion <= 0:
        raise ValueError("parameter count must be positive")
    if plan.bits_per_weight not in {4, 8, 16, 32}:
        raise ValueError("bits_per_weight must be 4, 8, 16 or 32")
    if plan.overhead_factor < 1.0:
        raise ValueError("overhead_factor must be at least 1.0")

    parameter_count = plan.parameters_billion * 1_000_000_000
    raw_bytes = parameter_count * plan.bits_per_weight / 8
    return raw_bytes * plan.overhead_factor


def estimate_kv_cache_bytes(
    layers: int,
    kv_heads: int,
    head_dimension: int,
    tokens: int,
    batch_size: int,
    bytes_per_value: int,
) -> int:
    values = [layers, kv_heads, head_dimension, tokens, batch_size, bytes_per_value]
    if any(value <= 0 for value in values):
        raise ValueError("all KV-cache dimensions must be positive")

    return (
        2
        * layers
        * kv_heads
        * head_dimension
        * tokens
        * batch_size
        * bytes_per_value
    )


def to_gib(byte_count: float) -> float:
    return byte_count / BYTES_PER_GIB


def main() -> None:
    plan = ModelPlan(
        name="Example 8B model",
        parameters_billion=8.0,
        bits_per_weight=4,
        overhead_factor=1.25,
    )

    weight_bytes = estimate_weight_bytes(plan)
    kv_bytes = estimate_kv_cache_bytes(
        layers=32,
        kv_heads=8,
        head_dimension=128,
        tokens=4096,
        batch_size=1,
        bytes_per_value=2,
    )

    print("model:", plan.name)
    print("planned weight memory (GiB):", round(to_gib(weight_bytes), 2))
    print("estimated KV cache (GiB):", round(to_gib(kv_bytes), 2))
    print("subtotal (GiB):", round(to_gib(weight_bytes + kv_bytes), 2))
    print("Add runtime buffers and operating-system headroom separately.")


if __name__ == "__main__":
    main()
