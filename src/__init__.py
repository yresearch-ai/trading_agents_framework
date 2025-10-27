"""
XBack - Lightweight backtesting framework for trading agents

This package provides a modular backtesting framework for trading agents
with support for various data providers, agents, and simulation engines.
"""

from .logging_config import setup_logging, setup_development_logging

__version__ = "0.1.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"

# Export main functions for logging configuration
__all__ = [
    "setup_logging",
    "setup_development_logging"
]
