import json
from typing import (
    Any,
    Dict,
    List,
)

from src.logging_config import get_logger


class ToolCallProcessor:
    """Processor for OpenAI tool calls.
    
    This class handles the execution of tool calls from OpenAI responses
    and manages the conversation history.
    """
    
    def __init__(self, trade_bridge: Any) -> None:
        """Initialize tool call processor.
        
        Args:
            trade_bridge: Bridge for executing trading operations.
        """
        self.trade_bridge = trade_bridge
        self.logger = get_logger("agent.tool_processor")
    
    def process_response(self, response: Any, messages: List[Dict[str, Any]]) -> None:
        """Process all tool calls from OpenAI response.
        
        Args:
            response: OpenAI API response containing tool calls.
            messages: Conversation history to update.
        """
        msg = response.choices[0].message
        
        num_calls = len(msg.tool_calls)
        self.logger.info(f"\n🔧 AI requested {num_calls} tool call(s)")
        
        for idx, call in enumerate(msg.tool_calls, 1):
            func_name = call.function.name
            func_args = json.loads(call.function.arguments or "{}")
            
            self.logger.info(f"\n  [{idx}/{num_calls}] Tool: {func_name}")
            self.logger.info(f"       Arguments: {func_args}")
            
            trade_result = getattr(self.trade_bridge, func_name)(**func_args)
            
            self._add_tool_call_to_messages(messages, call, trade_result)
            
            if trade_result.get("ok", False):
                self.logger.info(f"       ✅ Result: SUCCESS")
                self.logger.info(f"       Details: {trade_result}")
            else:
                self.logger.info(f"       ❌ Result: FAILED")
                self.logger.info(f"       Reason: {trade_result.get('reason', 'Unknown error')}")

    @staticmethod
    def _add_tool_call_to_messages(
            messages: List[Dict[str, Any]],
            call: Any,
            result: Dict[str, Any]
    ) -> None:
        """Add tool call to conversation history.
        
        Args:
            messages: Conversation history to update.
            call: Tool call object from OpenAI response.
            result: Result of tool execution.
        """
        messages.append({
            "role": "assistant",
            "content": None,
            "tool_calls": [{
                "id": call.id,
                "type": "function",
                "function": {
                    "name": call.function.name,
                    "arguments": call.function.arguments
                }
            }]
        })
        
        messages.append({
            "role": "tool",
            "tool_call_id": call.id,
            "name": call.function.name,
            "content": json.dumps(result),
        })
    
