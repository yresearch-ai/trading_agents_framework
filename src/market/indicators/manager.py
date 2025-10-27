from typing import List

import pandas as pd

from .abstract import AbstractIndicator


class IndicatorManager:
    """Manager for technical indicators.
    
    This class allows registering indicators and calculating their values
    for given market data.
    """
    
    def __init__(self, indicators: List[AbstractIndicator]) -> None:
        """Initialize indicator manager.
        
        Args:
            indicators: List of indicators to manage.
        """
        self.indicators = indicators

    def calculate_indicators(self, data: pd.DataFrame) -> None:
        """Calculate all registered indicators.
        
        Args:
            data: DataFrame with OHLCV market data.
        """
        for indicator in self.indicators:
            indicator.reset()
            indicator.calculate(data)

    def summary(self) -> str:
        """Get summary of all indicators.
        
        Returns:
            String with indicator names and current values.
        """
        summary = []
        for indicator in self.indicators:
            summary.append(f"{indicator.name} = {indicator.current_value}")

        return "\n".join(summary)
