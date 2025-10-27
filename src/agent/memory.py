
from datetime import datetime
from typing import (
    Any,
    Dict,
    List,
)


class AgentMemory:
    """Memory system for storing agent's previous analyses and decisions.
    
    This class provides a simple memory system that stores recent trading
    decisions and analyses to help agents make better future decisions.
    """

    def __init__(self, max_memory_size: int = 5):
        """Initialize the memory with a maximum number of stored entries.
        
        Args:
            max_memory_size: Maximum number of memory entries to keep.
        """
        self.max_memory_size = max_memory_size
        self.memory: List[Dict[str, Any]] = []

    def add_analysis(
            self,
            timestamp: datetime,
            price: float,
            decision: Dict[str, Any],
            portfolio_value: float,
            reasoning: str
    ) -> None:
        """Store a new analysis record in memory.
        
        Args:
            timestamp: When the analysis was performed.
            price: Market price at the time of analysis.
            decision: Trading decision made by the agent.
            portfolio_value: Portfolio value at the time of analysis.
            reasoning: Agent's reasoning for the decision.
        """
        memory_entry = {
            'timestamp': timestamp,
            'price': price,
            'decision': decision,
            'portfolio_value': portfolio_value,
            'reasoning': reasoning,
            'action': decision.get('action', 'hold'),
            'trades': decision.get('trades', 0),
        }

        self.memory.append(memory_entry)

        # Keep only the last *max_memory_size* entries
        if len(self.memory) > self.max_memory_size:
            self.memory = self.memory[-self.max_memory_size:]

    def get_memory_summary(self) -> str:
        """Return a concise summary of recent analyses.
        
        Returns:
            A formatted string containing the most recent analyses.
        """
        if not self.memory:
            return "No previous analyses available."

        summary_parts = [
            "PREVIOUS ANALYSES (Most Recent First):",
            "-" * 50,
        ]

        # Display up to the last five analyses
        for idx, entry in enumerate(reversed(self.memory), 1):
            summary_parts.append(f"{idx}. {entry['timestamp'].strftime('%Y-%m-%d %H:%M')}")
            summary_parts.append(f"   Price: ${entry['price']:.2f}")
            summary_parts.append(f"   Portfolio: ${entry['portfolio_value']:.2f}")
            summary_parts.append(f"   Decision: {entry['action'].upper()}")
            if entry['trades'] > 0:
                summary_parts.append(f"   Trades: {entry['trades']}")
            summary_parts.append(f"   Reasoning: {entry['reasoning']}")
            summary_parts.append("")

        return "\n".join(summary_parts)


