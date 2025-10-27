from src.trading import Portfolio
from src.agent.memory import AgentMemory
from src.market.data import MarketDataState
from src.market.indicators import IndicatorManager
from src.agent.strategy.abstract import AbstractStrategy


class PromptBuilder:
    """Builder for OpenAI agent prompts.
    
    This class constructs system and user prompts for the OpenAI trading agent,
    incorporating market data, portfolio information, and memory.
    """
    
    def __init__(
            self,
            strategy: AbstractStrategy,
            memory: AgentMemory,
            market_data_state: MarketDataState,
            indicator_manager: IndicatorManager,
            portfolio: Portfolio
    ):
        """Initialize prompt builder.
        
        Args:
            strategy: Strategy object for trading rules.
            memory: Memory object for previous analyses.
            market_data_state: Current market data state.
            indicator_manager: Indicator manager instance with current indicators.
            portfolio: Portfolio instance with current status.
        """
        self.strategy = strategy
        self.memory = memory
        self.market_data_state = market_data_state
        self.indicator_manager = indicator_manager
        self.portfolio = portfolio

    @staticmethod
    def build_system_prompt() -> str:
        """Build system prompt for the agent.
        
        Returns:
            System prompt string defining agent behavior.
        """
        return """
            You are an expert cryptocurrency trading AI with memory of your previous decisions. 
            Stay neutral and informative. Don't ask for user input or confirmations. Call for tools and provide your analysis and decision. 
            Analyze the following market data and make a trading decision based on current conditions AND your previous analyses. 
            Plan your decisions first and then call for tools.
            You can directly use action tools (buy, sell, short, cover, close_long, cover_all) to execute trades.
            For buy/sell/short/cover actions, specify usdt_amount (USDT amount to spend/sell) instead of trade count.
        """
    
    def build_user_prompt(self) -> str:
        """Build user prompt with current market data.
        
        Returns:
            User prompt string with market data and context.
        """
        portfolio_summary = self.portfolio.get_formatted_summary(self.market_data_state.price)
        memory_summary = self.memory.get_memory_summary()
        strategy_section = self.strategy.resume()
        # TODO remove hardcoded number
        last_price_data = self.market_data_state.previous_market_data.iloc[-20:].to_string()
        indicator_summary = self.indicator_manager.summary()
        
        return f"""
            You are an expert crypto trading AI. Use the available tools to make trading decisions based on the provided market data.
            CONTEXT (read-only):
            PORTFOLIO: {portfolio_summary}
            
            MEMORY: {memory_summary}

            LAST PRICE DATA (recent OHLCV): {last_price_data}
            
            INDICATORS: {indicator_summary}

            STRATEGY (strict):{strategy_section}
        """
