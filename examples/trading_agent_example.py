"""Test script for XBack trading framework.

This script demonstrates basic usage of the SimpleSimulation class
with OpenAI agent for cryptocurrency trading.
"""

from datetime import datetime

from src.simulation.simple import SimpleSimulation


def main() -> None:
    """Run a simple trading simulation."""
    sim = SimpleSimulation(
        "BTC-USD",
        initial_balance=1000,
        trade_size_percent=0.2,
        start_date=datetime.strptime("2025-01-01", "%Y-%m-%d"),
        end_date=datetime.strptime("2025-01-05", "%Y-%m-%d"),
        openai_model="gpt-5-nano",
        openai_api_key="your_token",
        strategy_prompt="Make as much money as possible",
    )

    sim.start(step_size=24)


if __name__ == "__main__":
    main()
