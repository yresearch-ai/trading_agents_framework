"""Simulation module for backtesting.

This module provides simulation engines for running backtests with trading agents
and market data.
"""

from .simple import SimpleSimulation
from .abstract import AbstractSimulation

__all__ = [
    "AbstractSimulation",
    "SimpleSimulation"
]