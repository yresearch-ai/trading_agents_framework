from abc import ABC, abstractmethod

from src.agent.memory import AgentMemory
from src.market.data import MarketDataState


class AbstractAgent(ABC):
    """Abstract base class for trading agents.
    
    This class defines the interface that all trading agents must implement.
    Agents are responsible for making trading decisions based on market data.
    """

    @abstractmethod
    def decide(self, market_data_state: MarketDataState) -> None:
        """Make a trading decision based on current market state.
        
        Args:
            market_data_state: Current market data including price and indicators.
            
        Raises:
            NotImplementedError: If not implemented by subclass.
        """
        raise NotImplementedError


class AbstractAgentWithMemory(AbstractAgent):
    """Abstract agent with memory capabilities.
    
    This class provides memory functionality for agents to store and recall
    previous analyses and decisions.
    """

    def __init__(self, memory_max_size: int):
        """Initialize agent with memory.
        
        Args:
            memory_max_size: Maximum number of memory entries to store.
        """
        self.memory = AgentMemory(memory_max_size)

    @abstractmethod
    def decide(self, market_data_state: MarketDataState) -> None:
        """Make a trading decision based on current market state.

        Args:
            market_data_state: Current market data including price and indicators.

        Raises:
            NotImplementedError: If not implemented by subclass.
        """
        raise NotImplementedError