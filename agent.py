import os
import json
from typing import Optional, Dict, Any
from openai import OpenAI
from dotenv import load_dotenv
import re
import json_repair
import random
import time

from adapters import deepseekAdapter as Adapter

load_dotenv()

class Agent:
    def __init__(
        self,
        name: str,
        system_prompt: str,
        top_p: float,
        temperature: float
    ):
        self.name = name
        self.system_prompt = system_prompt
        self.adapter = Adapter(name,system_prompt,temperature,top_p)
    def _build_messages(
            self,
            prompt,
            context: Optional[Dict[str, Any]] = None,
            response_format="text",
            schema = None
    ) -> list:
        sys_content = self.system_prompt
        if response_format == "json":
            sys_content += "\n\nIMPORTANT: Respond with valid JSON only. No markdown. No explanations."
        if schema:
            sys_content += f"""

Return EXACTLY this JSON structure:

{json.dumps(schema, indent=2)}

Do not add fields.
Do not omit commas.
Do not omit fields.
Output valid JSON only.

"""
        messages = [
            {"role": "system", "content": sys_content}
        ]
        user_content = prompt
        if context:
            context_str = json.dumps(context, indent=2)
            user_content = f"Context:\n{context_str}\nTask:\n{prompt}"
        messages.append({"role": "user", "content": user_content})
        return messages

    def run(self, prompt: str, context=None, response_format="text", schema=None, max_retries=5):
        messages = self._build_messages(prompt, context, response_format, schema)
        api_kwargs = {}
        if response_format == "json":
            api_kwargs["response_format"] = {"type": "json_object"}

        raw = None  # define early to avoid UnboundLocalError
        for attempt in range(max_retries + 1):
            try:
                raw = self.adapter.chat(messages, **api_kwargs)
                if response_format == "json":
                    return json_repair.loads(raw)
                return raw

            except Exception as e:
                # --- detect 503 ---
                is_503 = False
                status = getattr(e, 'status_code', None) or getattr(getattr(e, 'response', None), 'status_code', None)
                err_text = str(e).lower()

                if status == 503:
                    is_503 = True
                elif '503' in err_text or 'unavailable' in err_text or 'high demand' in err_text:
                    is_503 = True

                if is_503 and attempt < max_retries:
                    # exponential backoff: 2^attempt + jitter
                    delay = (2 ** attempt) + random.uniform(0, 1)
                    print(f"[{self.name}] 503 UNAVAILABLE – backing off {delay:.1f}s (attempt {attempt+1}/{max_retries})...")
                    time.sleep(delay)
                    continue  # retry

                # not a 503, or out of retries
                preview = (raw[:300] if raw else str(e)[:300])
                raise RuntimeError(f"{self.name} failed: {preview}") from e
        # never reached