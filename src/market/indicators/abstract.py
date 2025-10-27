from typing import Optional
from abc import ABC, abstractmethod

import pandas as pd


class AbstractIndicator(ABC):
    """Abstract base class for technical indicators.
    
    This class defines the interface for calculating technical indicators
    from market data.
    """

    def __init__(self, period: int) -> None:
        """Initialize indicator with period.
        
        Args:
            period: Period for indicator calculation.
        """
        self.period = period
        self.name = f"{self.__class__.__name__}({self.period})"
        self.current_value: Optional[float] = None

    def reset(self) -> None:
        """Reset indicator current value."""
        self.current_value = None

    @abstractmethod
    def calculate(self, data: pd.DataFrame) -> None:
        """Calculate indicator values from market data.
        
        Args:
            data: DataFrame with OHLCV market data.
            
        Returns:
            Series with indicator values.
            
        Raises:
            NotImplementedError: If not implemented by subclass.
        """
        raise NotImplementedError
