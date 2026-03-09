"""
LLM Client Module

Handles API calls to external LLM services (OpenAI, Groq, etc.)
Supports multiple providers with fallback options.
"""

import os
import json
from typing import Optional, Dict, Any

# Try to import openai, but provide fallback instructions if not installed
try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False


class LLMClient:
    """
    Client for interacting with LLM APIs.
    
    Supports multiple providers. Currently configured for OpenAI-compatible APIs
    which includes OpenAI, Groq, Together AI, and others.
    """
    
    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        model: str = "gpt-3.5-turbo",
        timeout: int = 60
    ):
        """
        Initialize the LLM client.
        
        Args:
            api_key: API key for the LLM service. If None, reads from env var.
            base_url: Custom base URL for API (for non-OpenAI providers like Groq).
                     If None, uses default OpenAI URL.
            model: Model name to use (default: gpt-3.5-turbo)
            timeout: Request timeout in seconds
        """
        if not OPENAI_AVAILABLE:
            raise ImportError(
                "The 'openai' package is required. "
                "Install it with: pip install openai"
            )
        
        # Get API key from parameter or environment
        self.api_key = api_key or os.getenv("LLM_API_KEY")
        if not self.api_key:
            raise ValueError(
                "LLM API key is required. "
                "Set it via LLM_API_KEY environment variable or pass to constructor."
            )
        
        # Get base URL from parameter or environment
        self.base_url = base_url or os.getenv("LLM_BASE_URL")
        
        # Get model from parameter or environment, with default
        self.model = os.getenv("LLM_MODEL") or model
        
        # Initialize OpenAI client
        client_kwargs = {"api_key": self.api_key}
        if self.base_url:
            client_kwargs["base_url"] = self.base_url
        
        self.client = OpenAI(**client_kwargs)
        self.timeout = timeout
    
    def generate_career_plan(
        self,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.7,
        max_tokens: int = 2000
    ) -> str:
        """
        Generate career plan by calling the LLM API.
        
        Args:
            system_prompt: The system prompt that sets LLM behavior
            user_prompt: The user prompt with student profile data
            temperature: Controls creativity (0.0 = deterministic, 1.0 = creative)
            max_tokens: Maximum tokens in response
        
        Returns:
            Generated career plan text
        
        Raises:
            Exception: If API call fails
        """
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=temperature,
                max_tokens=max_tokens,
                timeout=self.timeout
            )
            
            # Extract and return the generated content
            if response.choices and len(response.choices) > 0:
                return response.choices[0].message.content.strip()
            else:
                raise Exception("Empty response from LLM API")
                
        except Exception as e:
            # Re-raise with more context
            raise Exception(f"LLM API call failed: {str(e)}")
    
    def test_connection(self) -> Dict[str, Any]:
        """
        Test the API connection with a simple request.
        
        Returns:
            Dict with 'success' (bool) and 'message' (str)
        """
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "user", "content": "Say 'API connection successful'"}
                ],
                max_tokens=20
            )
            
            if response.choices and len(response.choices) > 0:
                content = response.choices[0].message.content.strip()
                return {
                    "success": True,
                    "message": f"API connection successful. Response: {content}"
                }
            else:
                return {
                    "success": False,
                    "message": "API returned empty response"
                }
                
        except Exception as e:
            return {
                "success": False,
                "message": f"API connection failed: {str(e)}"
            }


def get_llm_client() -> LLMClient:
    """
    Factory function to create LLM client from environment variables.
    
    Usage:
        llm = get_llm_client()
        career_plan = llm.generate_career_plan(system_prompt, user_prompt)
    
    Returns:
        Configured LLMClient instance
    """
    return LLMClient()
