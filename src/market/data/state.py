from datetime import datetime

import pandas as pd


class MarketDataState:
    """Represents the current state of market data.
    
    This class encapsulates market data for a specific point in time,
    including price and historical data.
    """

    def __init__(
            self,
            timestamp: datetime,
            price: float,
            previous_market_data: pd.DataFrame,
    ):
        """Initialize market data state.
        
        Args:
            timestamp: When this market data was recorded.
            price: Current market price.
            previous_market_data: Formatted string of recent market data.
        """
        self.timestamp = timestamp
        self.price = price
        self.previous_market_data = previous_market_data
