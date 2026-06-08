import os
import json
from typing import Optional, Dict, Any, List, Generator
from openai import OpenAI
from dotenv import load_dotenv
import re
from google import genai

load_dotenv()

class ollamaAdapter:
    def __init__(
        self,
        name: str,
        system_prompt: str,
        model: str = "llama3.2:3b",
        temperature: float = 0.2,
        max_tokens: int = 8192
    ):
        self.name = name
        self.system_prompt = system_prompt
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens

        # Ollama exposes OpenAI-compatible API at /v1
        # set OLLAMA_BASE_URL in.env if you're not on localhost
        base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1")
        api_key = os.getenv("OLLAMA_API_KEY", "ollama") # Ollama ignores key but client requires one

        self.client = OpenAI(base_url=base_url, api_key=api_key)

    def chat(self, messages: List[Dict[str, Any]], **kwargs) -> str:
        """Send full message history, return assistant text."""
        resp = self.client.chat.completions.create(
            model=kwargs.get("model", self.model),
            messages=messages,
            temperature=kwargs.get("temperature", self.temperature),
            max_tokens=kwargs.get("max_tokens", self.max_tokens),
            top_p=0.9,
            response_format=kwargs.get("response_format")
        )
        content = resp.choices[0].message.content or ""
        return self._clean_output(content)

    def _clean_output(self, text: str) -> str:
        """Strip reasoning tags, markdown fences, and extract first {...} block."""
        text = re.sub(r'<think>.*?</think>', '', text, flags=re.DOTALL).strip()
        # remove ```json fences
        text = re.sub(r'^```(?:json)?\s*', '', text)
        text = re.sub(r'\s*```$', '', text)
        # extract the largest {...} block
        m = re.search(r'\{[\s\S]*\}', text)
        return m.group(0).strip() if m else text.strip()

class openrouterAdapter:
    def __init__(
        self,
        name: str,
        system_prompt: str,
        model: str = "nvidia/nemotron-3-super-120b-a12b:free", # change to any OpenRouter model
        temperature: float = 0.3,
        max_tokens: int = 8192
    ):
        self.name = name
        self.system_prompt = system_prompt
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens

        # OpenRouter exposes OpenAI-compatible API at /api/v1
        base_url = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
        api_key = os.getenv("OPENROUTER_API_KEY")

        if not api_key:
            raise ValueError("OPENROUTER_API_KEY not found in.env")

        # OpenRouter recommends sending referer/title headers
        self.client = OpenAI(
            base_url=base_url,
            api_key=api_key,
            default_headers={
                "HTTP-Referer": os.getenv("OPENROUTER_SITE_URL", "http://localhost"),
                "X-Title": os.getenv("OPENROUTER_APP_NAME", self.name),
            }
        )

    def chat(self, messages: List[Dict[str, Any]], **kwargs) -> str:
        """Send full message history, return assistant text."""
        resp = self.client.chat.completions.create(
            model=kwargs.get("model", self.model),
            messages=messages,
            temperature=kwargs.get("temperature", self.temperature),
            max_tokens=kwargs.get("max_tokens", self.max_tokens),
            top_p=0.9,
            response_format=kwargs.get("response_format")
        )
        content = resp.choices[0].message.content or ""
        return self._clean_output(content)

    def _clean_output(self, text: str) -> str:
        """Strip reasoning tags, markdown fences, and extract first {...} block."""
        text = re.sub(r'<think>.*?</think>', '', text, flags=re.DOTALL).strip()
        # remove ```json fences
        text = re.sub(r'^```(?:json)?\s*', '', text)
        text = re.sub(r'\s*```$', '', text)
        # extract the largest {...} block
        m = re.search(r'\{[\s\S]*\}', text)
        return m.group(0).strip() if m else text.strip()

class googleAdapter:
    def __init__(
        self,
        name: str,
        system_prompt: str,
        model: str = "gemini-2.5-flash", # change to "gemini-2.5-pro" for max reasoning
        temperature: float = 0.2,
        max_tokens: int = 8192
    ):
        self.name = name
        self.system_prompt = system_prompt
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens

        # Google AI Studio exposes OpenAI-compatible API at /v1beta/openai/
        base_url = os.getenv("GOOGLE_BASE_URL", "https://generativelanguage.googleapis.com/v1beta/openai/")
        api_key = os.getenv("GOOGLE_API_KEY")

        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found in.env")

        self.client = OpenAI(base_url=base_url, api_key=api_key)

    def chat(self, messages: List[Dict[str, Any]], **kwargs) -> str:
        """Send full message history, return assistant text."""
        resp = self.client.chat.completions.create(
            model=kwargs.get("model", self.model),
            messages=messages,
            temperature=kwargs.get("temperature", self.temperature),
            max_tokens=kwargs.get("max_tokens", self.max_tokens),
            top_p=0.9,
            response_format=kwargs.get("response_format")
        )
        content = resp.choices[0].message.content or ""
        return self._clean_output(content)

    def _clean_output(self, text: str) -> str:
        """Strip reasoning tags, markdown fences, and extract first {...} block."""
        text = re.sub(r'<think>.*?</think>', '', text, flags=re.DOTALL).strip()
        # remove ```json fences
        text = re.sub(r'^```(?:json)?\s*', '', text)
        text = re.sub(r'\s*```$', '', text)
        # extract the largest {...} block
        m = re.search(r'\{[\s\S]*\}', text)
        return m.group(0).strip() if m else text.strip()

class deepseekAdapter:
    def __init__(
        self,
        name: str,
        system_prompt: str,
        temperature: float,
        top_p: float,
        model: str = "deepseek-v4-flash",
        max_tokens: int = 8192,
    ):
        self.name = name
        self.system_prompt = system_prompt
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.top_p = top_p

        # DeepSeek exposes an OpenAI-compatible API
        base_url = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
        api_key = os.getenv("DEEPSEEK_API_KEY")

        if not api_key:
            raise ValueError("DEEPSEEK_API_KEY not found in .env")

        self.client = OpenAI(base_url=base_url, api_key=api_key)

    def chat(self, messages: List[Dict[str, Any]], **kwargs) -> str:
        """Send full message history, return assistant text."""
        resp = self.client.chat.completions.create(
            model=kwargs.get("model", self.model),
            messages=messages,
            temperature=kwargs.get("temperature", self.temperature),
            max_tokens=kwargs.get("max_tokens", self.max_tokens),
            top_p=self.top_p,
            response_format=kwargs.get("response_format")
        )
        content = resp.choices[0].message.content or ""
        return self._clean_output(content)

    def _clean_output(self, text: str) -> str:
        """Strip reasoning tags, markdown fences, and extract first {...} block."""

        text = re.sub(
            r'<think>.*?</think>',
            '',
            text,
            flags=re.DOTALL
        ).strip()

        text = re.sub(r'^```(?:json)?\s*', '', text)
        text = re.sub(r'\s*```$', '', text)

        m = re.search(r'\{[\s\S]*\}', text)

        return m.group(0).strip() if m else text.strip()