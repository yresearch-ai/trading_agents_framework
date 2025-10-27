import logging
from datetime import datetime, timedelta

import yfinance as yf

from src.market.data.abstract import AbstractMarkerDataProvider


class YFinanceMarketDataProvider(AbstractMarkerDataProvider):
    """YFinance-based market data provider.
    
    This class fetches market data from Yahoo Finance using the yfinance library.
    """

    def __init__(
            self,
            symbol: str,
            start_date: datetime,
            end_date: datetime,
            candle_interval: str = "1h",
            warmap_period: timedelta = timedelta(days=10),
    ):
        """Initialize YFinance data provider.
        
        Args:
            symbol: Trading symbol (e.g., 'BTC-USD').
            start_date: Start date for data fetching.
            end_date: End date for data fetching.
            candle_interval: Candle interval (e.g., '1h', '1d').
            warmap_period: Period before start_date for warmup data.
        """
        super().__init__(
            symbol,
            start_date,
            end_date,
            candle_interval,
            warmap_period,
        )

        self.__supported_symbols = [
            # Crypto
            "BTC-USD", "ETH-USD", "ADA-USD", "DOT-USD", "LINK-USD",
            "LTC-USD", "BCH-USD", "XRP-USD", "BNB-USD", "SOL-USD",

            # Stocks
            "AAPL", "GOOGL", "MSFT", "AMZN", "TSLA", "META", "NVDA",
            "NFLX", "PYPL", "ADBE", "CRM", "INTC", "AMD", "ORCL",

            # Indices
            "^GSPC", "^IXIC", "^DJI", "^VIX",

            # Forex
            "EURUSD=X", "GBPUSD=X", "USDJPY=X", "AUDUSD=X"
        ]

    def load_data(self) -> None:
        """Load market data from Yahoo Finance.
        
        Raises:
            Exception: If symbol is not supported or data loading fails.
        """
        if not self.is_supported_symbol(self.symbol):
            raise Exception(f"Symbol {self.symbol} is not supported")

        try:
            ticker = yf.Ticker(self.symbol)
            self.history = ticker.history(
                start=self.warmap_start_date.strftime("%Y-%m-%d"),
                end=self.end_date.strftime("%Y-%m-%d"),
                interval=self.candle_interval,
                auto_adjust=True,
                prepost=False
            )
        except Exception as e:
            logging.error(f"Error loading data: {e}")

        if not self.history.empty:
            self.validate_history_data()

    def is_supported_symbol(self, symbol: str) -> bool:
        """Check if symbol is supported by YFinance.
        
        Args:
            symbol: Trading symbol to check.
            
        Returns:
            True if symbol is supported, False otherwise.
        """
        return symbol in self.__supported_symbols
