"""Toy version of Experiment 01. EVERY NUMBER HERE IS MADE UP to show the moving parts; nothing is calibrated.

Two camps with different (illustrative) moral-foundation profiles; five kinds of headline coded by framing. For each
headline: who feels better or worse, do the camps move toward or away from each other, who is moved to vote.
Run: python examples/polarization_toy.py
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from ripple import Population, ResponseModel, Simulation, goal_table, homophily_network  # noqa: E402

TRAITS = ["care", "fairness", "loyalty", "authority", "sanctity", "liberty"]
# illustrative profiles (mean, sd) on a 0-1 scale: placeholders, to be replaced by published survey statistics
PROFILES = {
    "camp_A": (np.array([0.75, 0.72, 0.40, 0.38, 0.35, 0.55]), np.full(6, 0.12)),
    "camp_B": (np.array([0.58, 0.60, 0.62, 0.64, 0.60, 0.68]), np.full(6, 0.12)),
}
SIGNALS = ["care", "fairness", "loyalty", "authority", "sanctity", "liberty", "outgroup_blame", "civic_call", "hope"]
HEADLINES = {
    "care framing":           [1, 0, 0, 0, 0, 0, 0, 0, .5],
    "order and tradition":    [0, 0, .6, 1, .6, 0, 0, 0, .3],
    "blame the other side":   [.3, .3, .3, .3, 0, 0, 1, 0, -.6],
    "shared stakes, vote":    [.5, .5, .5, .3, 0, .5, 0, 1, .8],
    "freedom under threat":   [0, 0, 0, 0, 0, 1, .4, .4, -.4],
}


def illustrative_weights(rng):
    """Made-up W (traits x signals) and b (signals) per channel. A framing lands harder on people who emphasise that
    foundation (W). The shared part (b): hope lifts mood and warmth for everyone; blame cools warmth for everyone but
    raises motivation; a civic call raises motivation."""
    d, k = len(TRAITS), len(SIGNALS)
    match = np.zeros((d, k))
    match[:, :6] = np.eye(6)
    W = {"affect": 4.0 * match + 0.1 * rng.normal(size=(d, k)),
         "outgroup_warmth": 1.0 * match + 0.1 * rng.normal(size=(d, k)),
         "motivation": 2.0 * match + 0.1 * rng.normal(size=(d, k))}
    b = {c: np.zeros(k) for c in W}
    S = SIGNALS.index
    b["affect"][S("hope")] = 0.5
    b["affect"][S("outgroup_blame")] = -0.2
    b["outgroup_warmth"][S("outgroup_blame")] = -0.8
    b["outgroup_warmth"][S("hope")] = 0.4
    b["motivation"][S("outgroup_blame")] = 0.5
    b["motivation"][S("civic_call")] = 0.6
    return W, b


def main():
    rng = np.random.default_rng(1)
    pop = Population.synthetic(PROFILES, {"camp_A": 300, "camp_B": 300}, TRAITS, seed=2)
    pop.X = pop.X - pop.X.mean(axis=0)          # centre: reactions are relative to the average person
    W, b = illustrative_weights(rng)
    resp = ResponseModel(W, SIGNALS, b)
    A = homophily_network(pop.groups, k=12, cross_share=0.15, seed=3)
    print(f"{'headline':24s} {'feel A':>8s} {'feel B':>8s} {'vote A':>8s} {'vote B':>8s} {'together':>9s}")
    for name, a in HEADLINES.items():
        sim = Simulation(pop, resp, A, lam=0.4, rho=0.0)
        z = sim.run(np.array([a], float))[-1]
        t = goal_table(z, pop, resp)
        print(f"{name:24s} {t['affect']['camp_A']:8.2f} {t['affect']['camp_B']:8.2f} "
              f"{t['motivation']['camp_A']:8.2f} {t['motivation']['camp_B']:8.2f} {t['toward_understanding']:9.2f}")
    print("\nNumbers are illustrative only (made-up profiles and weights). 'together' > 0 means the camps warm to each other.")


if __name__ == "__main__":
    main()
