from datetime import datetime


class Trade:
    """Represents a single trading transaction.
    
    This class stores information about individual trades including
    action, amount, price, and P&L.
    """

    def __init__(
            self,
            symbol: str,
            action: str,
            amount: float,
            price: float,
            pnl: float,
            timestamp: datetime
    ):
        """Initialize a trade record.
        
        Args:
            symbol: Trading symbol (e.g., 'BTC-USD').
            action: Trade action ('buy', 'sell', 'short', 'cover').
            amount: Amount of the asset traded.
            price: Price at which the trade was executed.
            pnl: Profit/loss from this trade.
            timestamp: When the trade was executed.
        """
        self.symbol = symbol
        self.action = action
        self.amount = amount
        self.price = price
        self.pnl = pnl
        self.timestamp = timestamp
