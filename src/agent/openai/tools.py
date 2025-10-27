from typing import (
    Any,
    Dict,
    List,
)


class OpenAITool:
    """Class for defining OpenAI function calling tools.
    
    This class provides a structured way to define tools that can be called
    by OpenAI models during conversations.
    """

    def __init__(self, name: str, description: str, parameters: Dict[str, Any] = None, required: List[str] = None):
        """Initialize OpenAI tool.
        
        Args:
            name: Tool name for OpenAI to call.
            description: Description of what the tool does.
            parameters: Tool parameters schema.
            required: List of required parameters.
        """
        self.name = name
        self.description = description
        self.parameters = parameters or {}
        self.required = required or []

    def to_dict(self) -> Dict[str, Any]:
        """Convert tool to OpenAI-compatible dictionary.
        
        Returns:
            Dictionary with tool definition for OpenAI API.
        """
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": {
                    "type": "object",
                    "properties": self.parameters,
                    "required": self.required
                }
            }
        }


def build_openai_tools() -> List[Dict[str, Any]]:
    """Build OpenAI tools for trading operations.
    
    Returns:
        List of tool dictionaries for OpenAI function calling.
    """
    tools = [
        OpenAITool(
            name="buy",
            description="Execute a buy using USDT amount to spend.",
            parameters={"usdt_amount": {"type": "number", "minimum": 1}},
            required=["usdt_amount"]
        ),
        OpenAITool(
            name="sell",
            description="Execute a sell using USDT amount to sell.",
            parameters={"usdt_amount": {"type": "number", "minimum": 1}},
            required=["usdt_amount"]
        ),
        OpenAITool(
            name="short",
            description="Execute a short using USDT amount to short.",
            parameters={"usdt_amount": {"type": "number", "minimum": 1}},
            required=["usdt_amount"]
        ),
        OpenAITool(
            name="cover",
            description="Execute a cover using USDT amount to cover.",
            parameters={"usdt_amount": {"type": "number", "minimum": 1}},
            required=["usdt_amount"]
        ),
        OpenAITool(
            name="close_long",
            description="Execute selling the full current long position.",
            parameters={},
            required=[]
        ),
        OpenAITool(
            name="cover_all",
            description="Execute covering the full current short position.",
            parameters={},
            required=[]
        )
    ]

    return [tool.to_dict() for tool in tools]
