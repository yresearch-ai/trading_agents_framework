from typing import Optional

from src.trading import Trader
from src.logging_config import get_logger
from src.market.data import MarketDataState
from src.agent.openai.client import OpenAIClient
from src.market.indicators import IndicatorManager
from src.agent.openai.tools import build_openai_tools
from src.agent.abstract import AbstractAgentWithMemory
from src.agent.openai.prompt_builder import PromptBuilder
from src.agent.openai.tool_processor import ToolCallProcessor
from src.agent.openai.trade_bridge import OpenAITradingBridge
from src.agent.openai.strategy import OpenAIConservativeStrategy


class OpenAIAgent(AbstractAgentWithMemory):
    """OpenAI-powered trading agent using function calling.
    
    This agent uses OpenAI's function calling capabilities to make
    trading decisions based on market data and technical indicators.
    """

    def __init__(
            self,
            model: str,
            api_key: str,
            trader: Trader,
            strategy_prompt: Optional[str] = None,
            trade_size_percent: float = 0.2,
            memory_max_size: int = 15,
            max_reasoning_steps: int = 8,
    ):
        """Initialize OpenAI agent.
        
        Args:
            model: OpenAI model to use (e.g., 'gpt-4').
            api_key: OpenAI API key.
            trader: Trader instance for executing trades.
            strategy_prompt: Custom strategy prompt for the agent.
            trade_size_percent: Percentage of balance to use per trade.
            memory_max_size: Maximum number of memory entries.
            max_reasoning_steps: Maximum reasoning steps per decision.
        """
        super().__init__(memory_max_size)

        self.openai_client = OpenAIClient(model, api_key)
        self.strategy = OpenAIConservativeStrategy(trade_size_percent=trade_size_percent)
        self.trader = trader
        
        if strategy_prompt is not None:
            self.strategy.strategy = strategy_prompt

        self.trade_size_percent = trade_size_percent
        self.max_reasoning_steps = max_reasoning_steps
        self.tools = build_openai_tools()

        self.logger = get_logger("agent.openai")

    def decide(
            self,
            market_data_state: MarketDataState,
            indicator_manager: IndicatorManager
    ) -> None:
        """Make a trading decision based on market state.
        
        Args:
            market_data_state: Current market data state.
            indicator_manager: Indicator manager instance with current indicators.
        """
        self.logger.info("=" * 20)
        self.logger.info("STARTING DECISION PROCESS")
        self.logger.info("=" * 20)
        
        # Log current market state
        self.logger.info(f"Current Price: ${market_data_state.price:.2f}")
        self.logger.info(f"Portfolio Balance: ${self.trader.portfolio.current_balance:.2f}")
        self.logger.info(f"Long Position: {self.trader.portfolio.long_position:.6f}")
        self.logger.info(f"Short Position: {self.trader.portfolio.short_position:.6f}")
        
        # create prompt builder
        prompt_builder = PromptBuilder(
            self.strategy,
            self.memory,
            market_data_state,
            indicator_manager,
            self.trader.portfolio
        )
        trade_bridge = OpenAITradingBridge(self.trader, market_data_state, self.trade_size_percent)
        tool_processor = ToolCallProcessor(trade_bridge)
        
        # build messages
        system_prompt = prompt_builder.build_system_prompt()
        user_prompt = prompt_builder.build_user_prompt()
        
        self.logger.info("\n--- SYSTEM PROMPT ---")
        self.logger.info(system_prompt.strip())
        self.logger.info("\n--- USER PROMPT (CONTEXT) ---")
        self.logger.info(user_prompt.strip())
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
        
        self.logger.info("\n" + "=" * 20)
        self.logger.info("STARTING REASONING LOOP")
        self.logger.info("=" * 20)

        for step in range(self.max_reasoning_steps):
            self.logger.info(f"\n--- REASONING STEP {step + 1}/{self.max_reasoning_steps} ---")
            
            response = self.openai_client.call_with_tools(messages)
            
            # Log AI response content if available
            msg_content = response.choices[0].message.content
            if msg_content:
                self.logger.info(f"AI Reasoning: {msg_content}")

            if not self.openai_client.has_tool_calls(response):
                self.logger.info("No tool calls in response - AI decided to hold or finished reasoning")
                if msg_content:
                    self.logger.info(f"Final AI message: {msg_content}")
                break

            tool_processor.process_response(response, messages)
        
        self.logger.info("\n" + "=" * 20)
        self.logger.info("DECISION PROCESS COMPLETED")
        self.logger.info("=" * 20)
