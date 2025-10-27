from typing import Optional


class AbstractStrategy:
    """Abstract base class for trading strategies.
    
    This class defines the interface for trading strategies including
    strategy rules, risk management, and configuration.
    """

    def __init__(
            self,
            name: Optional[str] = None,
            strategy: str = "",
            rules: str = "",
            risk: str = "",
            trade_size_percent: float = 0.2
    ):
        """Initialize strategy with configuration.
        
        Args:
            name: Optional name for the strategy.
            strategy: Strategy description and rules.
            rules: Additional trading rules.
            risk: Risk management guidelines.
            trade_size_percent: Maximum percentage of balance to use per trade.
        """
        self.name = name
        self.__strategy = strategy
        self.__rules = rules
        self.__risk = risk
        self.trade_size_percent = trade_size_percent

    @property
    def strategy(self) -> str:
        """Get strategy description.
        
        Returns:
            Strategy description string.
        """
        return self.__strategy

    @strategy.setter
    def strategy(self, strategy_prompt: str) -> None:
        """Set strategy description with validation.
        
        Args:
            strategy_prompt: Strategy description to set.
            
        Raises:
            TypeError: If strategy_prompt is not a string.
            ValueError: If strategy_prompt is empty or too long.
        """
        if not isinstance(strategy_prompt, str):
            raise TypeError("Strategy prompt must be a string")
        
        if len(strategy_prompt) == 0:
            raise ValueError("Strategy prompt must be a non-empty string")
        
        if len(strategy_prompt) > 1000:
            raise ValueError("Strategy prompt must be less than 1000 characters")
        
        self.__strategy = strategy_prompt

    @property
    def rules(self) -> str:
        return self.__rules

    @rules.setter
    def rules(self, rules: str) -> None:
        if not isinstance(rules, str):
            raise TypeError("Rules must be a string")
        
        if len(rules) == 0:
            raise ValueError("Rules must be a non-empty string")
        
        self.__rules = rules

    @property
    def risk(self) -> str:
        return self.__risk

    @risk.setter
    def risk(self, risk: str) -> None:
        if not isinstance(risk, str):
            raise TypeError("Risk must be a string")
        
        if len(risk) == 0:
            raise ValueError("Risk must be a non-empty string")
        
        self.__risk = risk

    def resume(self) -> str:
        """Get formatted strategy summary.
        
        Returns:
            Formatted string with strategy, rules, and risk information.
        """
        return (f"Strategy: {self.__strategy} \n"
                f"Rules: {self.rules} \n"
                f"Risk: {self.__risk} \n"
                f"Position Sizing: Maximum {self.trade_size_percent*100:.0f}% of balance per trade \n")

    # TODO ???
    def export_to(self) -> str:
        pass

    # TODO ???
    def import_from(self) -> str:
        pass
