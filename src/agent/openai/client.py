from typing import (
    Any,
    Dict,
    List,
)

from openai import OpenAI

from src.logging_config import get_logger
from src.agent.openai.tools import build_openai_tools


class OpenAIClient:
    """Client for interacting with OpenAI API.
    
    This class handles communication with OpenAI's API for function calling
    and chat completions.
    """
    
    def __init__(self, model: str, api_key: str):
        """Initialize OpenAI client.
        
        Args:
            model: OpenAI model to use (e.g., 'gpt-4').
            api_key: OpenAI API key for authentication.
            
        Raises:
            ValueError: If API key is invalid or empty.
            Exception: If OpenAI client initialization fails.
        """
        self.logger = get_logger("agent.openai.client")
        
        if not api_key or not api_key.strip():
            raise ValueError("OpenAI API key cannot be empty")
        
        if not api_key.startswith('sk-'):
            raise ValueError("OpenAI API key must start with 'sk-'")
        
        self.model = model
        self.client = OpenAI(api_key=api_key)
        self.tools = build_openai_tools()
        
        self.logger.info(f"Initialized OpenAI client with model: {model}")
        
        # Validate API key with a simple request
        self._validate_api_key()
    
    def _validate_api_key(self) -> None:
        """Validate OpenAI API key by making a simple request.
        
        Raises:
            Exception: If API key is invalid or request fails.
        """
        self.logger.info("Validating OpenAI API key...")
        try:
            # Simple request to validate API key
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": "test"}],
            )
            # If request succeeded, key is valid
            self.logger.info("✅ API key validated successfully")
        except Exception as e:
            error_msg = str(e).lower()
            if "invalid_api_key" in error_msg or "incorrect api key" in error_msg:
                self.logger.error(f"❌ Invalid OpenAI API key: {e}")
                raise Exception(f"Invalid OpenAI API key: {e}")
            elif "insufficient_quota" in error_msg:
                self.logger.error(f"❌ OpenAI API quota exceeded: {e}")
                raise Exception(f"OpenAI API quota exceeded: {e}")
            elif "rate_limit" in error_msg:
                self.logger.error(f"❌ OpenAI API rate limit exceeded: {e}")
                raise Exception(f"OpenAI API rate limit exceeded: {e}")
            else:
                self.logger.error(f"❌ OpenAI API validation failed: {e}")
                raise Exception(f"OpenAI API validation failed: {e}")
    
    def call_with_tools(self, messages: List[Dict[str, Any]]) -> Any:
        """Call OpenAI API with tools enabled.
        
        Args:
            messages: List of message objects for the conversation.
            
        Returns:
            OpenAI API response with potential tool calls.
        """
        self.logger.info(f"🤖 Calling OpenAI API (model: {self.model})...")
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            tools=self.tools,
            tool_choice="auto",
        )
        
        # Log token usage
        usage = response.usage
        self.logger.info(f"📊 Token usage - Prompt: {usage.prompt_tokens}, "
                        f"Completion: {usage.completion_tokens}, "
                        f"Total: {usage.total_tokens}")
        
        return response

    @staticmethod
    def has_tool_calls(response: Any) -> bool:
        """Check if response contains tool calls.
        
        Args:
            response: OpenAI API response object.
            
        Returns:
            True if response contains tool calls, False otherwise.
        """
        return bool(response.choices[0].message.tool_calls)
