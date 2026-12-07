import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import ripple  # noqa: E402
from ripple import Population, ResponseModel, Simulation, goal_table, homophily_network  # noqa: E402


def small():
    prof = {"g0": (np.array([1.0, -1.0]), np.full(2, 0.01)), "g1": (np.array([-1.0, 1.0]), np.full(2, 0.01))}
    pop = Population.synthetic(prof, {"g0": 20, "g1": 20}, ["t0", "t1"], seed=0)
    W = {"affect": np.eye(2), "outgroup_warmth": np.zeros((2, 2)), "motivation": np.ones((2, 2)) * 0.1}
    return pop, ResponseModel(W, ["s0", "s1"])


def test_same_signal_opposite_directions():
    pop, resp = small()
    u = resp.respond(pop.X, np.array([1.0, 0.0]))
    assert u[pop.groups == 0, 0].mean() > 0 > u[pop.groups == 1, 0].mean()


def test_network_rows_normalised_and_mostly_within_group():
    pop, _ = small()
    A = homophily_network(pop.groups, k=10, cross_share=0.2, seed=1)
    assert np.allclose(A.sum(axis=1), 1)
    within = sum(A[i, pop.groups == pop.groups[i]].sum() for i in range(pop.n)) / pop.n
    assert 0.75 <= within <= 0.85


def test_no_influence_means_response_only():
    pop, resp = small()
    A = homophily_network(pop.groups, seed=1)
    z = Simulation(pop, resp, A, lam=0.0, rho=0.0).run(np.array([[1.0, 0.0]]))[-1]
    assert np.allclose(z, resp.respond(pop.X, np.array([1.0, 0.0])))


def test_memory_fades():
    pop, resp = small()
    A = homophily_network(pop.groups, seed=1)
    z = Simulation(pop, resp, A, lam=0.0, rho=0.5).run(np.array([[1.0, 0.0], [0.0, 0.0], [0.0, 0.0]]))
    assert abs(z[2]).max() < abs(z[0]).max()


def test_goals_reported_per_group_and_never_combined():
    pop, resp = small()
    A = homophily_network(pop.groups, seed=1)
    z = Simulation(pop, resp, A).run(np.array([[1.0, 0.0]]))[-1]
    t = goal_table(z, pop, resp)
    assert set(t["affect"]) == {"g0", "g1"}
    assert not any(n in dir(ripple) for n in ("total_score", "overall_score", "combined_score"))
