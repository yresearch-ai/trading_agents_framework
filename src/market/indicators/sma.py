import pandas as pd

from src.market.indicators.abstract import AbstractIndicator


class SMA(AbstractIndicator):
    """Simple Moving Average indicator.
    
    This indicator calculates the average price over a specified period.
    """

    def calculate(self, data: pd.DataFrame) -> None:
        """Calculate SMA for the latest data point.
        
        Args:
            data: DataFrame with OHLCV market data.
            
        Returns:
            SMA value for the latest data point.
        """
        sma = data['close'].rolling(window=self.period).mean()
        self.current_value = sma.iloc[-1] if not sma.empty else 0.0
