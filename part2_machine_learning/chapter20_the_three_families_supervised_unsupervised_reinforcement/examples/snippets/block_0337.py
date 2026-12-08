"""tournament.py — compare bandit strategies across many seeds."""
from __future__ import annotations

import csv
import math
import random
import statistics
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Result:
    strategy: str
    environment: str
    seed: int
    wins: int
    rounds: int

    @property
    def rate(self) -> float:
        return self.wins / self.rounds


def choose_epsilon_greedy(rng, pulls, wins, t, epsilon):
    if t < len(pulls) or rng.random() < epsilon:
        return rng.randrange(len(pulls))
    rates = [wins[i] / max(pulls[i], 1) for i in range(len(pulls))]
    return max(range(len(pulls)), key=lambda i: rates[i])


def choose_ucb(rng, pulls, wins, t, epsilon, c=0.6):
    if t < len(pulls):
        return t
    scores = []
    for i in range(len(pulls)):
        rate = wins[i] / max(pulls[i], 1)
        bonus = c * math.sqrt(math.log(t + 1) / max(pulls[i], 1))
        scores.append(rate + bonus)
    return max(range(len(scores)), key=lambda i: scores[i])


STRATEGIES = {
    "first": lambda rng, p, w, t, eps: 0,
    "random": lambda rng, p, w, t, eps: rng.randrange(len(p)),
    "epsilon": choose_epsilon_greedy,
    "ucb": choose_ucb,
}


def simulate(strategy: str, payouts: tuple[float, ...], rounds: int, seed: int,
             epsilon: float = 0.1, switch_at: int | None = None,
             switched: tuple[float, ...] | None = None) -> Result:
    rng = random.Random(seed)
    arms = list(payouts)
    pulls = [0] * len(arms)
    wins = [0] * len(arms)
    for t in range(rounds):
        if switch_at is not None and switched is not None and t == switch_at:
            arms = list(switched)                      # the world changes
        arm = STRATEGIES[strategy](rng, pulls, wins, t, epsilon)
        pulls[arm] += 1
        if rng.random() < arms[arm]:
            wins[arm] += 1
    name = "stationary" if switch_at is None else f"switch@{switch_at}"
    return Result(strategy, name, seed, sum(wins), rounds)


def summarise(results: list[Result], best_rate: float) -> list[dict]:
    rows = []
    for strategy in sorted({r.strategy for r in results}):
        for environment in sorted({r.environment for r in results}):
            rates = [r.rate for r in results
                     if r.strategy == strategy and r.environment == environment]
            if not rates:
                continue
            rows.append({
                "strategy": strategy,
                "environment": environment,
                "runs": len(rates),
                "mean_rate": round(statistics.mean(rates), 3),
                "worst_rate": round(min(rates), 3),
                "best_rate": round(max(rates), 3),
                "mean_regret": round(best_rate - statistics.mean(rates), 3),
            })
    return rows


def main() -> int:
    payouts = (0.3, 0.5)
    rounds = 200
    results: list[Result] = []
    for seed in range(30):
        for strategy in STRATEGIES:
            results.append(simulate(strategy, payouts, rounds, seed))
            results.append(simulate(strategy, payouts, rounds, seed,
                                    switch_at=100, switched=(0.5, 0.3)))

    rows = summarise(results, best_rate=max(payouts))
    out = Path("tournament_results.csv")
    with open(out, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    for row in rows:
        print(f"{row['environment']:<12} {row['strategy']:<8} "
              f"mean={row['mean_rate']:.3f} worst={row['worst_rate']:.3f} "
              f"regret={row['mean_regret']:+.3f}")
    print(f"\nwritten: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
