"""Rank segments and accounts for a fictional go-to-market case."""
import json
from pathlib import Path

CASE = Path(__file__).resolve().parents[1] / "data" / "case.json"


def segment_score(ratings, weights):
    """Weighted rating on a 0-100 scale. Ratings run from 1 to 5."""
    total = sum(weights.values())
    if total <= 0:
        raise ValueError("weights must add up to more than zero")
    return sum(weights[k] * (ratings[k] - 1) / 4 for k in weights) / total * 100


def rank_segments(case, weights=None):
    weights = weights or case["weights"]
    scored = [(s["name"], segment_score(s["ratings"], weights)) for s in case["segments"]]
    return sorted(scored, key=lambda x: -x[1])


def account_priority(account):
    """Signal first, then site count, then whether a contact is known."""
    return (account["signal_strength"] * 20
            + min(account["sites"], 10) * 2
            + (20 if account["contact_known"] else 0))


def next_step(account):
    if account["signal_strength"] == 0:
        return "Hold: no reason to write yet"
    if not account["contact_known"]:
        return "Research the right contact"
    return "Draft a message for human review"


def robustness(case, shift=10):
    """Does the top segment survive moving each weight up or down?"""
    top = rank_segments(case)[0][0]
    results = []
    for key in case["weights"]:
        for delta in (-shift, shift):
            weights = dict(case["weights"])
            weights[key] = max(0, weights[key] + delta)
            results.append(rank_segments(case, weights)[0][0] == top)
    return sum(results), len(results)


if __name__ == "__main__":
    case = json.loads(CASE.read_text())
    for name, score in rank_segments(case):
        print(f"{int(score * 10 + 0.5) / 10:5.1f}  {name}")
    held, runs = robustness(case)
    print(f"Top segment unchanged in {held} of {runs} weight changes")
    for a in sorted(case["accounts"], key=account_priority, reverse=True):
        print(f"{account_priority(a):3d}  {a['name']}: {next_step(a)}")
