import logging
from typing import Optional
from datetime import datetime

from src.logging_config import get_logger
from src.trading import Trader, Portfolio
from src.agent.openai.agent import OpenAIAgent
from src.simulation.abstract import AbstractSimulation
from src.market.data.providers import YFinanceMarketDataProvider
from src.market.indicators import (
    RSI,
    SMA,
    IndicatorManager,
)


class SimpleSimulation(AbstractSimulation):
    """Simple trading simulation implementation.
    
    This class provides a basic simulation that runs an OpenAI agent
    against historical market data.
    """

    def __init__(
            self,
            symbol: str,
            initial_balance: float,
            trade_size_percent: float,
            start_date: datetime,
            end_date: datetime,
            openai_model: str = "gpt-5-nano",
            openai_api_key: Optional[str] = None,
            strategy_prompt: Optional[str] = None,
    ) -> None:
        """Initialize simple simulation.
        
        Args:
            symbol: Trading symbol (e.g., 'BTC-USD').
            initial_balance: Starting balance for the portfolio.
            start_date: Start date for the simulation.
            end_date: End date for the simulation.
            openai_model: OpenAI model to use.
            openai_api_key: OpenAI API key for authentication.
            strategy_prompt: Custom strategy prompt for the agent.
            
        Raises:
            Exception: If OpenAI API key is not provided.
        """
        if openai_api_key is None:
            raise Exception("OpenAI API key not provided")

        # TODO: portfolio in trader?
        self.portfolio = Portfolio(symbol, initial_balance)
        self.market_data = YFinanceMarketDataProvider(
            symbol,
            start_date,
            end_date,
        )
        self.agent = OpenAIAgent(
            openai_model,
            openai_api_key,
            Trader(self.portfolio),
            strategy_prompt,
            trade_size_percent=trade_size_percent
        )
        self.indicator_manager = IndicatorManager([SMA(30), SMA(50), RSI(7)])
        self.logger = get_logger("simulation")

    def start(self, step_size: int = 1) -> None:
        """Start the simulation.
        
        Args:
            step_size: Number of candles to skip between decisions.
            
        Raises:
            Exception: If simulation fails to run.
        """
        try:
            self.market_data.load_data()
            for market_data_state in self.market_data.next_state(step_size=step_size):
                self.indicator_manager.calculate_indicators(market_data_state.previous_market_data)
                self.agent.decide(market_data_state, self.indicator_manager)
                self.logger.info(self.portfolio.get_short_summary(market_data_state.price))
        except Exception as e:
            self.logger.error(f"Simulation failed: {e}")
            raise

        self.logger.info('Simulation completed')

    def resume(self) -> None:
        """Resume a paused simulation.
        
        Currently not implemented.
        """
        pass
