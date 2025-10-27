from abc import ABC, abstractmethod


class AbstractSimulation(ABC):
    """Abstract base class for trading simulations.
    
    This class defines the interface for running trading simulations
    with different agents and market data.
    """

    @abstractmethod
    def start(self, step_size: int = 1) -> None:
        """Start the simulation.
        
        Args:
            step_size: Number of candles to skip between decisions.
            
        Raises:
            NotImplementedError: If not implemented by subclass.
        """
        raise NotImplementedError

    @abstractmethod
    def resume(self) -> None:
        """Resume a paused simulation.
        
        Raises:
            NotImplementedError: If not implemented by subclass.
        """
        raise NotImplementedError
        