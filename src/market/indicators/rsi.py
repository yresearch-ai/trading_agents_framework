import pandas as pd

from src.market.indicators.abstract import AbstractIndicator


class RSI(AbstractIndicator):
    """Relative Strength Index indicator.
    
    This indicator measures the speed and magnitude of price changes
    to identify overbought or oversold conditions.
    """

    def calculate(self, data: pd.DataFrame) -> None:
        """Calculate RSI for the latest data point.
        
        Args:
            data: DataFrame with OHLCV market data.
            
        Returns:
            RSI value for the latest data point (0-100).
        """
        delta = data['close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=self.period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=self.period).mean()
        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))
        self.current_value = rsi.iloc[-1] if not rsi.empty else 50.0
