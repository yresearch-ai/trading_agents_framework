from typing import Any

from src.trading.trade import Trade
from src.market.data import MarketDataState
from src.trading.portfolio import Portfolio


class Trader:
    """Executes trading operations and manages trade records.
    
    This class handles the execution of trading operations and maintains
    a record of all trades in the portfolio.
    """
    
    def __init__(self, portfolio: Portfolio) -> None:
        """Initialize trader with a portfolio.
        
        Args:
            portfolio: Portfolio instance to manage.
        """
        self.portfolio = portfolio

    def buy(self, market_data_state: MarketDataState, amount: float) -> None:
        """Execute a buy order.
        
        Args:
            market_data_state: Current market data state.
            amount: Amount of asset to buy.
        """
        price = market_data_state.price
        cost = amount * price
        
        # Update balance
        self.portfolio.current_balance -= cost
        
        # RECALCULATE AVERAGE POSITION PRICE
        if self.portfolio.long_position > 0:
            # Already have position - recalculate average price
            total_cost = (self.portfolio.long_position * self.portfolio.long_avg_price) + cost
            total_amount = self.portfolio.long_position + amount
            self.portfolio.long_avg_price = total_cost / total_amount
        else:
            # First purchase
            self.portfolio.long_avg_price = price
        
        self.portfolio.long_position += amount
        
        # Record trade
        trade = Trade(
            symbol=self.portfolio.symbol,
            action="buy",
            amount=amount,
            price=price,
            pnl=0.0,  # No PnL yet
            timestamp=market_data_state.timestamp
        )
        self.portfolio.trades.append(trade)

    def sell(self, market_data_state: MarketDataState, amount: float) -> None:
        """Execute a sell order.
        
        Args:
            market_data_state: Current market data state.
            amount: Amount of asset to sell.
        """
        price = market_data_state.price
        revenue = amount * price
        
        # CALCULATE PnL BEFORE UPDATING POSITION
        pnl = amount * (price - self.portfolio.long_avg_price)
        
        # Update balance and position
        self.portfolio.current_balance += revenue
        self.portfolio.long_position -= amount
        self.portfolio.realized_pnl += pnl
        
        # Record trade with correct PnL
        trade = Trade(
            symbol=self.portfolio.symbol,
            action="sell",
            amount=amount,
            price=price,
            pnl=pnl,
            timestamp=market_data_state.timestamp
        )
        self.portfolio.trades.append(trade)

    def short(self, market_data_state: MarketDataState, amount: float) -> None:
        """Execute a short position.
        
        Args:
            market_data_state: Current market data state.
            amount: Amount of asset to short.
        """
        price = market_data_state.price
        revenue = amount * price
        
        # Update balance
        self.portfolio.current_balance += revenue
        
        # RECALCULATE AVERAGE SHORT POSITION PRICE
        if self.portfolio.short_position > 0:
            # Already have short position - recalculate average price
            total_revenue = (self.portfolio.short_position * self.portfolio.short_avg_price) + revenue
            total_amount = self.portfolio.short_position + amount
            self.portfolio.short_avg_price = total_revenue / total_amount
        else:
            # First short position
            self.portfolio.short_avg_price = price
        
        self.portfolio.short_position += amount
        
        # Record trade
        trade = Trade(
            symbol=self.portfolio.symbol,
            action="short",
            amount=amount,
            price=price,
            pnl=0.0,  # No PnL yet
            timestamp=market_data_state.timestamp
        )
        self.portfolio.trades.append(trade)

    def cover(self, market_data_state: MarketDataState, amount: float) -> None:
        """Cover a short position.
        
        Args:
            market_data_state: Current market data state.
            amount: Amount of short position to cover.
        """
        price = market_data_state.price
        cost = amount * price
        
        # CALCULATE PnL BEFORE UPDATING POSITION
        pnl = amount * (self.portfolio.short_avg_price - price)
        
        # Update balance and position
        self.portfolio.current_balance -= cost
        self.portfolio.short_position -= amount
        self.portfolio.realized_pnl += pnl
        
        # Record trade with correct PnL
        trade = Trade(
            symbol=self.portfolio.symbol,
            action="cover",
            amount=amount,
            price=price,
            pnl=pnl,
            timestamp=market_data_state.timestamp
        )
        self.portfolio.trades.append(trade)
