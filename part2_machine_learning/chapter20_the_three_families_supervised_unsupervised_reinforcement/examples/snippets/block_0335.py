"""bandit.py — three decision strategies against the same two-armed machine."""
import random

ARMS = (0.3, 0.5)          # probability of reward for arm 0 and arm 1


def run(strategy: str, rounds: int = 200, seed: int = 0, epsilon: float = 0.1):
    rng = random.Random(seed)
    pulls = [0, 0]
    wins = [0, 0]

    for t in range(rounds):
        if strategy == "first":
            arm = 0
        elif strategy == "random":
            arm = rng.randrange(2)
        elif strategy == "epsilon":
            if t < 2 or rng.random() < epsilon:
                arm = rng.randrange(2)                      # explore
            else:
                rate0 = wins[0] / max(pulls[0], 1)
                rate1 = wins[1] / max(pulls[1], 1)
                arm = 0 if rate0 >= rate1 else 1            # exploit
        else:
            raise ValueError(f"unknown strategy: {strategy}")

        pulls[arm] += 1
        if rng.random() < ARMS[arm]:
            wins[arm] += 1

    return pulls, sum(wins)


if __name__ == "__main__":
    for strategy in ("first", "random", "epsilon"):
        pulls, total = run(strategy)
        print(f"{strategy:>8}: pulls={pulls} wins={total} rate={total / 200:.3f}")
