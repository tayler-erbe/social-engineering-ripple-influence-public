"""Per-goal measures, reported per group. There is deliberately NO function that combines them into one score: a single
total hides which group is helped and which is hurt."""
from __future__ import annotations

import numpy as np

from .model import Population, ResponseModel


def per_group(z: np.ndarray, pop: Population, response: ResponseModel) -> dict:
    """z: N x channels at one time. Returns {channel: {group: mean}} plus within-group spread."""
    out = {}
    for ci, c in enumerate(response.channels):
        out[c] = {g: float(z[pop.groups == gi, ci].mean()) for gi, g in enumerate(pop.group_names)}
        out[c + "_spread"] = {g: float(z[pop.groups == gi, ci].std()) for gi, g in enumerate(pop.group_names)}
    return out


def warmth_gap_change(z: np.ndarray, pop: Population, response: ResponseModel, channel: str = "outgroup_warmth") -> float:
    """Mean change in warmth toward the other group, averaged over groups so no group is left out.
    Positive = the groups move toward understanding; negative = they move apart."""
    ci = response.channels.index(channel)
    return float(np.mean([z[pop.groups == gi, ci].mean() for gi in range(len(pop.group_names))]))


def goal_table(z: np.ndarray, pop: Population, response: ResponseModel) -> dict:
    """Everything a message does, goal by goal, group by group."""
    t = per_group(z, pop, response)
    if "outgroup_warmth" in response.channels:
        t["toward_understanding"] = warmth_gap_change(z, pop, response)
    return t
