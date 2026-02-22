"""
Mock LLM Service for development/testing without API rate limits.
"""

from app.services.base.base_llm_service import BaseLLMService
import logging

logger = logging.getLogger(__name__)


class MockLLMService(BaseLLMService):
    """
    Mock LLM that returns predefined responses for testing.
    Useful when API quotas are exceeded or for development.
    """

    async def initialize(self) -> None:
        """Initialize mock service."""
        logger.info("🎭 Mock LLM Service initialized")

    async def generate(
        self,
        prompt: str,
        conversation_history: list[dict] | None = None,
        **kwargs,
    ) -> str:
        """Generate mock response without calling external API."""
        
        mock_responses = {
            "hello": "Hello! I'm SuperAgent, a mock AI assistant. How can I help you today?",
            "help": "I can assist you with:\n- Answering questions\n- Analyzing documents\n- Tool integration\n- And much more!",
            "weather": "I don't have real-time weather data, but I can help you find weather information!",
            "time": "As a mock LLM, I don't have real-time capabilities, but I can tell you that time is relative!",
            "default": f"Mock response to: {prompt[:50]}... This is a development LLM for testing purposes.",
        }

        prompt_lower = prompt.lower()
        
        for key, response in mock_responses.items():
            if key in prompt_lower:
                return response
        
        return mock_responses["default"]

    async def shutdown(self) -> None:
        """Cleanup mock service."""
        logger.info("🎭 Mock LLM Service shutdown")
