from datetime import datetime
from typing import Dict, List

from src.trading.trade import Trade


class Portfolio:
    """Portfolio management for tracking trades and positions.
    
    This class manages a trading portfolio including balance, positions,
    and trade history.
    """

    def __init__(
            self,
            symbol: str,
            initial_balance: float,
    ):
        """Initialize portfolio with starting balance.
        
        Args:
            symbol: Trading symbol (e.g., 'BTC-USD').
            initial_balance: Starting balance in base currency.
        """
        self.symbol = symbol
        self.initial_balance = initial_balance
        self.current_balance = initial_balance

        self.balance_history: Dict[datetime, float] = {}
        self.trades: List[Trade] = []

        self.long_position = 0.0
        self.short_position = 0.0
        self.long_avg_price = 0.0  # Average price of long positions
        self.short_avg_price = 0.0  # Average price of short positions
        self.realized_pnl = 0.0

    def unrealized_pnl(self, current_symbol_price: float) -> float:
        """Calculate unrealized profit/loss for current positions.
        
        Args:
            current_symbol_price: Current market price of the symbol.
            
        Returns:
            Unrealized P&L amount.
        """
        unrealized_pnl = 0.0

        # Long position P&L
        if self.long_position > 0:
            unrealized_pnl += self.long_position * (current_symbol_price - self.long_avg_price)

        # Short position P&L
        if self.short_position > 0:
            unrealized_pnl += self.short_position * (self.short_avg_price - current_symbol_price)

        return unrealized_pnl

    def total_value(self, current_price: float) -> float:
        """Calculate total portfolio value including unrealized P&L.
        
        Args:
            current_price: Current market price.
            
        Returns:
            Total portfolio value.
        """
        # Current balance + position value
        long_value = self.long_position * current_price
        short_value = self.short_position * current_price
        total_value = self.current_balance + long_value - short_value
        
        return total_value

    def get_short_summary(self, current_price: float) -> str:
        """Get a brief portfolio summary in one line.
        
        Args:
            current_price: Current price for calculations.
            
        Returns:
            Brief summary in one line.
        """
        portfolio_value = self.total_value(current_price)
        total_return = ((portfolio_value / self.initial_balance) - 1) * 100
        unrealized_pnl = self.unrealized_pnl(current_price)
        total_pnl = self.realized_pnl + unrealized_pnl
        
        # Determine position
        if self.long_position > 0:
            position_info = f"LONG {self.long_position:.4f} @ ${self.long_avg_price:.2f}"
        elif self.short_position > 0:
            position_info = f"SHORT {self.short_position:.4f} @ ${self.short_avg_price:.2f}"
        else:
            position_info = "NO POSITION"
        
        return (f"${portfolio_value:,.0f} ({total_return:+.1f}%) | "
                f"Cash: ${self.current_balance:,.0f} | "
                f"P&L: ${total_pnl:+.0f} | "
                f"{position_info} | "
                f"Trades: {len(self.trades)}")

    def get_formatted_summary(self, current_price: float) -> str:
        """Get a formatted summary of portfolio status.
        
        Args:
            current_price: Current market price for calculations.
            
        Returns:
            Formatted string with portfolio summary.
        """
        portfolio_value = self.total_value(current_price)
        unrealized_pnl = self.unrealized_pnl(current_price)
        total_return = ((portfolio_value / self.initial_balance) - 1) * 100

        summary_parts = []

        # Header
        summary_parts.append("=== PORTFOLIO SUMMARY ===")

        # Balance and Value
        summary_parts.append("\n--- BALANCE & VALUE ---")
        summary_parts.append(f"Initial Balance: ${self.initial_balance:,.2f}")
        summary_parts.append(f"Current Cash Balance: ${self.current_balance:,.2f}")
        summary_parts.append(f"Total Portfolio Value: ${portfolio_value:,.2f}")
        summary_parts.append(f"Total Return: {total_return:+.2f}%")

        # Long Position Details
        if self.long_position > 0:
            summary_parts.append("\n=== LONG POSITION ===")
            summary_parts.append(f"Symbol: {self.symbol}")
            summary_parts.append(f"Current Price: ${current_price:.2f}")
            summary_parts.append(f"Position: {self.long_position:.6f} @ ${self.long_avg_price:.2f}")
            long_value = self.long_position * current_price
            long_pnl = self.long_position * (current_price - self.long_avg_price)
            summary_parts.append(f"Value: ${long_value:,.2f}")
            summary_parts.append(f"Unrealized P&L: ${long_pnl:+.2f}")

        # Short Position Details
        if self.short_position > 0:
            summary_parts.append("\n=== SHORT POSITION ===")
            summary_parts.append(f"Symbol: {self.symbol}")
            summary_parts.append(f"Current Price: ${current_price:.2f}")
            summary_parts.append(f"Position: {self.short_position:.6f} @ ${self.short_avg_price:.2f}")
            short_value = self.short_position * current_price
            short_pnl = self.short_position * (self.short_avg_price - current_price)
            summary_parts.append(f"Value: ${short_value:,.2f}")
            summary_parts.append(f"Unrealized P&L: ${short_pnl:+.2f}")

        # Positions Summary (if no positions)
        if self.long_position == 0 and self.short_position == 0:
            summary_parts.append("\n--- POSITIONS ---")
            summary_parts.append("No open positions")

        # P&L Summary
        summary_parts.append("\n--- P&L SUMMARY ---")
        summary_parts.append(f"Realized P&L: ${self.realized_pnl:+,.2f}")
        summary_parts.append(f"Unrealized P&L: ${unrealized_pnl:+,.2f}")
        summary_parts.append(f"Total P&L: ${self.realized_pnl + unrealized_pnl:+,.2f}")

        # Trading Statistics
        summary_parts.append("\n--- TRADING STATISTICS ---")
        summary_parts.append(f"Total Trades: {len(self.trades)}")

        if self.trades:
            # Calculate win rate
            profitable_trades = [t for t in self.trades if t.pnl > 0]
            losing_trades = [t for t in self.trades if t.pnl < 0]
            neutral_trades = [t for t in self.trades if t.pnl == 0]

            win_rate = (len(profitable_trades) / len(self.trades)) * 100 if self.trades else 0

            summary_parts.append(f"Profitable Trades: {len(profitable_trades)}")
            summary_parts.append(f"Losing Trades: {len(losing_trades)}")
            summary_parts.append(f"Neutral Trades: {len(neutral_trades)}")
            summary_parts.append(f"Win Rate: {win_rate:.1f}%")

            if profitable_trades:
                avg_win = sum(t.pnl for t in profitable_trades) / len(profitable_trades)
                summary_parts.append(f"Average Win: ${avg_win:+.2f}")

            if losing_trades:
                avg_loss = sum(t.pnl for t in losing_trades) / len(losing_trades)
                summary_parts.append(f"Average Loss: ${avg_loss:+.2f}")

        # Recent Trades
        if self.trades:
            summary_parts.append("\n--- RECENT TRADES (Last 5) ---")
            recent_trades = self.trades[-5:]
            for trade in recent_trades:
                trade_text = f"{trade.timestamp.strftime('%Y-%m-%d %H:%M')} | "
                trade_text += f"{trade.action.upper()} {trade.amount:.6f} @ ${trade.price:.2f} | "
                trade_text += f"P&L: ${trade.pnl:+.2f}"
                summary_parts.append(trade_text)
        else:
            summary_parts.append("\n--- RECENT TRADES ---")
            summary_parts.append("No trades executed yet")

        return "\n".join(summary_parts)
