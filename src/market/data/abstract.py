import logging
from typing import Iterator
from abc import abstractmethod
from datetime import (
    datetime,
    timezone,
    timedelta,
)

import pandas as pd

from src.market.data.state import MarketDataState


class AbstractMarkerDataProvider:
    """Abstract base class for market data providers.
    
    This class defines the interface for fetching and providing market data
    for backtesting and simulation purposes.
    """

    def __init__(
            self,
            symbol: str,
            start_date: datetime,
            end_date: datetime,
            candle_interval: str,
            warmap_period: timedelta = timedelta(days=10),
    ):
        """Initialize market data provider.
        
        Args:
            symbol: Trading symbol (e.g., 'BTC-USD').
            start_date: Start date for data fetching.
            end_date: End date for data fetching.
            candle_interval: Candle interval (e.g., '1h', '1d').
            warmap_period: Period before start_date for warmup data.
        """
        self.symbol = symbol
        self.start_date = start_date
        self.end_date = end_date
        self.candle_interval = candle_interval
        self.warmap_start_date = self.start_date - warmap_period

        self.history: pd.DataFrame = pd.DataFrame()
    
    @abstractmethod
    def load_data(self) -> pd.DataFrame:
        """Load market data from the data source.
        
        Returns:
            DataFrame with OHLCV market data.
            
        Raises:
            NotImplementedError: If not implemented by subclass.
        """
        raise NotImplementedError

    @abstractmethod
    def is_supported_symbol(self, symbol: str) -> bool:
        """Check if symbol is supported by this provider.
        
        Args:
            symbol: Trading symbol to check.
            
        Returns:
            True if symbol is supported, False otherwise.
            
        Raises:
            NotImplementedError: If not implemented by subclass.
        """
        raise NotImplementedError

    def next_state(self, step_size: int = 1) -> Iterator[MarketDataState]:
        """Generate market data states for simulation.
        
        Args:
            step_size: Number of candles to skip between states.
            
        Yields:
            MarketDataState objects for each simulation step.
            
        Raises:
            ValueError: If no data is available or start date is invalid.
        """
        if self.history.empty:
            raise ValueError("No data available")

        start_date = self.start_date.replace(tzinfo=timezone.utc)
        mask = self.history.index >= start_date
        if not mask.any():
            raise ValueError("No data available for the start date")
        
        start_index = mask.argmax()

        for index in range(start_index, len(self.history), step_size):
            row = self.history.iloc[index]
            current_state = MarketDataState(
                self.history.index[index],
                row['close'],
                self.history.iloc[:index]
            )
            yield current_state

    def validate_history_data(self) -> None:
        """Validate and clean historical data.
        
        This method ensures the data has required columns and proper format.
        """
        if not self.history.empty:
            self.history.sort_index()
            self.history.columns = [col.lower() for col in self.history.columns]

            # TODO should be refactored properly
            required_columns = ['open', 'high', 'low', 'close', 'volume']
            for col in required_columns:
                if col not in self.history.columns:
                    logging.warning(f"Missing column {col} for {self.symbol}")
                    self.history = pd.DataFrame()
                    return
