"""Ripple influence: an outside signal acting on a network of people with different characteristics."""
from .goals import goal_table, per_group, warmth_gap_change
from .model import Population, ResponseModel, Simulation, homophily_network

__all__ = ["Population", "ResponseModel", "Simulation", "homophily_network", "goal_table", "per_group",
           "warmth_gap_change"]
