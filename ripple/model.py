"""Ripple influence: an outside signal acting on a network of people with different characteristics.

    u_i(t)[c] = tanh(x_i^T W_c a(t) + b_c . a(t))    immediate response, per outcome channel c
    s(t+1)    = (1 - lam) * u(t) + lam * A s(t)      spread along relationships (Friedkin-Johnsen form)
    z(t+1)    = rho * z(t) + s(t+1)                  memory: reactions accumulate and fade

All numbers supplied by the examples are illustrative until calibrated against public data.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np


@dataclass
class Population:
    """N people: characteristics X (N x d), a group label per person, trait and group names."""
    X: np.ndarray
    groups: np.ndarray
    trait_names: list[str]
    group_names: list[str]

    @classmethod
    def synthetic(cls, profiles: dict[str, tuple[np.ndarray, np.ndarray]], sizes: dict[str, int],
                  trait_names: list[str], seed: int = 0) -> "Population":
        """Draw a synthetic population from per-group trait means and standard deviations (group-level statistics
        only; no individual records)."""
        rng = np.random.default_rng(seed)
        xs, gs = [], []
        names = list(profiles)
        for gi, g in enumerate(names):
            mu, sd = profiles[g]
            xs.append(rng.normal(mu, sd, size=(sizes[g], len(mu))))
            gs.append(np.full(sizes[g], gi))
        return cls(np.vstack(xs), np.concatenate(gs), trait_names, names)

    @property
    def n(self) -> int:
        return self.X.shape[0]


@dataclass
class ResponseModel:
    """W[c] (d x k) for each outcome channel c: how each characteristic interacts with each signal feature.
    b[c] (k,): the part of a signal's effect that is the same for everyone (e.g. blame cools warmth across the board)."""
    W: dict[str, np.ndarray]
    signal_names: list[str]
    b: dict[str, np.ndarray] = field(default_factory=dict)

    @property
    def channels(self) -> list[str]:
        return list(self.W)

    def respond(self, X: np.ndarray, a: np.ndarray) -> np.ndarray:
        """Immediate response u (N x channels) to signal a (k,), each value in (-1, 1)."""
        return np.stack([np.tanh(X @ self.W[c] @ a + (self.b[c] @ a if c in self.b else 0.0)) for c in self.channels],
                        axis=1)


def homophily_network(groups: np.ndarray, k: int = 12, cross_share: float = 0.15, seed: int = 0) -> np.ndarray:
    """Row-normalised relationship matrix: each person listens to k others, a `cross_share` of them from other groups."""
    rng = np.random.default_rng(seed)
    n = len(groups)
    A = np.zeros((n, n))
    idx = np.arange(n)
    for i in range(n):
        same = idx[(groups == groups[i]) & (idx != i)]
        other = idx[groups != groups[i]]
        n_cross = int(round(k * cross_share)) if len(other) else 0
        pick = list(rng.choice(same, size=min(k - n_cross, len(same)), replace=False))
        if n_cross:
            pick += list(rng.choice(other, size=min(n_cross, len(other)), replace=False))
        A[i, pick] = 1.0
    return A / np.maximum(A.sum(axis=1, keepdims=True), 1)


@dataclass
class Simulation:
    pop: Population
    response: ResponseModel
    A: np.ndarray
    lam: float = 0.4          # strength of social influence (0 = none)
    rho: float = 0.8          # how long a reaction lingers (0 = gone next step)
    history: list[np.ndarray] = field(default_factory=list)

    def run(self, signals: np.ndarray, settle: int = 3) -> np.ndarray:
        """Run a sequence of signals (T x k). Each step: respond, spread `settle` times, add to memory.
        Returns z over time (T x N x channels)."""
        n, m = self.pop.n, len(self.response.channels)
        z = np.zeros((n, m))
        out = []
        for a in signals:
            u = self.response.respond(self.pop.X, a)
            s = u.copy()
            for _ in range(settle):
                s = (1 - self.lam) * u + self.lam * self.A @ s
            z = self.rho * z + s
            out.append(z.copy())
        self.history = out
        return np.stack(out)
