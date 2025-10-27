from typing import Optional

from src.agent.strategy.abstract import AbstractStrategy


class OpenAIConservativeStrategy(AbstractStrategy):
    """Conservative trading strategy for OpenAI agents.
    
    This strategy implements a trend-based approach with strict risk management
    for cryptocurrency trading.
    """

    def __init__(self, name: Optional[str] = None, trade_size_percent: float = 0.2):
        """Initialize conservative strategy.
        
        Args:
            name: Optional name for the strategy.
            trade_size_percent: Maximum percentage of balance to use per trade.
        """
        default_strategy = """
            Trading Strategy Prompt: Trend-Based Strategy with Strict Risk Management
            Indicators Used:
            SMA50 (Simple Moving Average, 50-period)
            EMA200 (Exponential Moving Average, 200-period)
            Short Position:
            OPEN short position when price is above 108k, cover short position as soon as price is below 105k
        """
        default_risk = f"""
        - Prefer HOLD if evidence is weak or contradictory.
        - All price and indicator data is already provided above - no need to call get_indicators or get_price_data tools.
        - Make your decision based on the provided data and execute the appropriate action.
        - RISK MANAGEMENT: Never risk more than {trade_size_percent*100:.0f}% of current balance in a single trade.
        - Always consider position sizing and risk management before executing trades.
        """

        super().__init__(name, strategy=default_strategy, risk=default_risk, trade_size_percent=trade_size_percent)
