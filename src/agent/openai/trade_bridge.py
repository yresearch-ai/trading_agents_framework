
from typing import Any, Dict

from src.trading import Trader
from src.market.data import MarketDataState
from src.logging_config import get_logger


class OpenAITradingBridge:
    """Bridge between OpenAI agent and trading operations.
    
    This class converts OpenAI tool calls into trading operations and provides
    feedback to the AI agent about the results.
    """
    
    def __init__(self, trader: Trader, market_data_state: MarketDataState, trade_size_percent: float = 0.2) -> None:
        """Initialize trading bridge.
        
        Args:
            trader: Trader instance for executing operations.
            market_data_state: Current market data state.
            trade_size_percent: Maximum percentage of balance to use per trade.
        """
        self.trader = trader
        self.market_data_state = market_data_state
        self.trade_size_percent = trade_size_percent
        self.logger = get_logger("agent.trade_bridge")

    def buy(self, usdt_amount: float) -> Dict[str, Any]:
        """Execute a buy order.
        
        Args:
            usdt_amount: Amount in USDT to spend on the purchase.
            
        Returns:
            Dictionary with operation result and details.
        """
        self.logger.info(f"💰 BUY request: ${usdt_amount:.2f} USDT")
        
        # Validation
        if usdt_amount <= 0:
            self.logger.info(f"   ❌ Invalid amount: {usdt_amount}")
            return {"ok": False, "reason": "invalid usdt_amount"}
        
        # Trade size limit
        max_amount = self.trader.portfolio.current_balance * self.trade_size_percent
        if usdt_amount > max_amount:
            self.logger.info(f"   ⚠️  Amount limited from ${usdt_amount:.2f} to ${max_amount:.2f} ({self.trade_size_percent*100}% of balance)")
            usdt_amount = max_amount  # Limit trade size
        
        if self.trader.portfolio.current_balance < usdt_amount:
            self.logger.info(f"   ❌ Insufficient balance: ${self.trader.portfolio.current_balance:.2f} < ${usdt_amount:.2f}")
            return {"ok": False, "reason": "insufficient balance"}

        # Execute through trader
        try:
            current_price = self.market_data_state.price
            amount_to_buy = usdt_amount / current_price  # Convert USDT to coin amount
            self.logger.info(f"   📈 Executing BUY: {amount_to_buy:.6f} coins at ${current_price:.2f}")
            self.trader.buy(self.market_data_state, amount_to_buy)
            self.logger.info(f"   ✅ BUY executed successfully")
            return {"ok": True, "action": "buy", "usdt_amount": usdt_amount, "amount": amount_to_buy}
        except Exception as e:
            self.logger.info(f"   ❌ BUY failed: {str(e)}")
            return {"ok": False, "reason": str(e)}

    def sell(self, usdt_amount: float) -> Dict[str, Any]:
        """Execute a sell order.
        
        Args:
            usdt_amount: Amount in USDT to sell.
            
        Returns:
            Dictionary with operation result and details.
        """
        self.logger.info(f"💵 SELL request: ${usdt_amount:.2f} USDT worth")
        
        # Validation
        if usdt_amount <= 0:
            self.logger.info(f"   ❌ Invalid amount: {usdt_amount}")
            return {"ok": False, "reason": "invalid usdt_amount"}
        
        current_price = self.market_data_state.price
        amount_to_sell = usdt_amount / current_price  # Convert USDT to coin amount for selling
        
        if self.trader.portfolio.long_position < amount_to_sell:
            self.logger.info(f"   ❌ Insufficient long position: {self.trader.portfolio.long_position:.6f} < {amount_to_sell:.6f}")
            return {"ok": False, "reason": "insufficient long position"}

        # Execute through trader
        try:
            self.logger.info(f"   📉 Executing SELL: {amount_to_sell:.6f} coins at ${current_price:.2f}")
            self.trader.sell(self.market_data_state, amount_to_sell)
            self.logger.info(f"   ✅ SELL executed successfully")
            return {"ok": True, "action": "sell", "usdt_amount": usdt_amount, "amount": amount_to_sell}
        except Exception as e:
            self.logger.info(f"   ❌ SELL failed: {str(e)}")
            return {"ok": False, "reason": str(e)}

    def short(self, usdt_amount: float) -> Dict[str, Any]:
        """Execute a short position.
        
        Args:
            usdt_amount: Amount in USDT to short.
            
        Returns:
            Dictionary with operation result and details.
        """
        self.logger.info(f"🔻 SHORT request: ${usdt_amount:.2f} USDT")
        
        # Validation
        if usdt_amount <= 0:
            self.logger.info(f"   ❌ Invalid amount: {usdt_amount}")
            return {"ok": False, "reason": "invalid usdt_amount"}
        
        # Trade size limit
        max_amount = self.trader.portfolio.current_balance * self.trade_size_percent
        if usdt_amount > max_amount:
            self.logger.info(f"   ⚠️  Amount limited from ${usdt_amount:.2f} to ${max_amount:.2f} ({self.trade_size_percent*100}% of balance)")
            usdt_amount = max_amount  # Limit trade size
        
        if self.trader.portfolio.current_balance < usdt_amount:
            self.logger.info(f"   ❌ Insufficient balance: ${self.trader.portfolio.current_balance:.2f} < ${usdt_amount:.2f}")
            return {"ok": False, "reason": "insufficient balance"}

        # Execute through trader
        try:
            current_price = self.market_data_state.price
            amount_to_short = usdt_amount / current_price  # Convert USDT to coin amount for shorting
            self.logger.info(f"   📉 Executing SHORT: {amount_to_short:.6f} coins at ${current_price:.2f}")
            self.trader.short(self.market_data_state, amount_to_short)
            self.logger.info(f"   ✅ SHORT executed successfully")
            return {"ok": True, "action": "short", "usdt_amount": usdt_amount, "amount": amount_to_short}
        except Exception as e:
            self.logger.info(f"   ❌ SHORT failed: {str(e)}")
            return {"ok": False, "reason": str(e)}

    def cover(self, usdt_amount: float) -> Dict[str, Any]:
        """Cover a short position.
        
        Args:
            usdt_amount: Amount in USDT to cover.
            
        Returns:
            Dictionary with operation result and details.
        """
        self.logger.info(f"🔼 COVER request: ${usdt_amount:.2f} USDT worth")
        
        # Validation
        if usdt_amount <= 0:
            self.logger.info(f"   ❌ Invalid amount: {usdt_amount}")
            return {"ok": False, "reason": "invalid usdt_amount"}
        
        current_price = self.market_data_state.price
        amount_to_cover = usdt_amount / current_price  # Convert USDT to coin amount for covering
        
        if self.trader.portfolio.short_position < amount_to_cover:
            self.logger.info(f"   ❌ Insufficient short position: {self.trader.portfolio.short_position:.6f} < {amount_to_cover:.6f}")
            return {"ok": False, "reason": "insufficient short position"}

        # Execute through trader
        try:
            self.logger.info(f"   📈 Executing COVER: {amount_to_cover:.6f} coins at ${current_price:.2f}")
            self.trader.cover(self.market_data_state, amount_to_cover)
            self.logger.info(f"   ✅ COVER executed successfully")
            return {"ok": True, "action": "cover", "usdt_amount": usdt_amount, "amount": amount_to_cover}
        except Exception as e:
            self.logger.info(f"   ❌ COVER failed: {str(e)}")
            return {"ok": False, "reason": str(e)}

    def close_long(self) -> Dict[str, Any]:
        """Close all long positions.
        
        Returns:
            Dictionary with operation result and details.
        """
        self.logger.info(f"🚪 CLOSE_LONG request")
        
        # Close entire long position
        if self.trader.portfolio.long_position <= 0:
            self.logger.info(f"   ❌ No long position to close")
            return {"ok": False, "reason": "no long position to close"}

        # Execute through trader
        try:
            amount_to_sell = self.trader.portfolio.long_position
            current_price = self.market_data_state.price
            self.logger.info(f"   📉 Closing entire long position: {amount_to_sell:.6f} coins at ${current_price:.2f}")
            self.trader.sell(self.market_data_state, amount_to_sell)
            self.logger.info(f"   ✅ CLOSE_LONG executed successfully")
            return {"ok": True, "action": "close_long", "amount": amount_to_sell}
        except Exception as e:
            self.logger.info(f"   ❌ CLOSE_LONG failed: {str(e)}")
            return {"ok": False, "reason": str(e)}

    def cover_all(self) -> Dict[str, Any]:
        """Cover all short positions.
        
        Returns:
            Dictionary with operation result and details.
        """
        self.logger.info(f"🚪 COVER_ALL request")
        
        # Cover entire short position
        if self.trader.portfolio.short_position <= 0:
            self.logger.info(f"   ❌ No short position to cover")
            return {"ok": False, "reason": "no short position to cover"}

        # Execute through trader
        try:
            amount_to_cover = self.trader.portfolio.short_position
            current_price = self.market_data_state.price
            self.logger.info(f"   📈 Covering entire short position: {amount_to_cover:.6f} coins at ${current_price:.2f}")
            self.trader.cover(self.market_data_state, amount_to_cover)
            self.logger.info(f"   ✅ COVER_ALL executed successfully")
            return {"ok": True, "action": "cover_all", "amount": amount_to_cover}
        except Exception as e:
            self.logger.info(f"   ❌ COVER_ALL failed: {str(e)}")
            return {"ok": False, "reason": str(e)}