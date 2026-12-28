"""The model backend: a local LLM served by llama.cpp.

llama.cpp's ``llama serve`` speaks the OpenAI chat completions API, tool
calling included, so the client is plain HTTP with no SDK. Tool calls need the
Jinja chat template, which is on by default (older builds need ``--jinja``):

    llama serve -hf unsloth/gemma-4-E4B-it-GGUF:Q4_0 --port 9931

Configure with environment variables:

    LLM_BASE_URL     default http://localhost:9931/v1
    LLM_MODEL        default "local" (llama serve serves whatever it loaded)
    LLM_API_KEY      only if you started llama serve with --api-key
    LLM_TEMPERATURE  default 0; use >0 when measuring attack success rates
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from typing import Any, Protocol

Message = dict[str, Any]


class ChatModel(Protocol):
    def chat(self, messages: list[Message], tools: list[dict]) -> Message:
        """Return one assistant message (OpenAI format, may hold tool_calls)."""


class LlamaCppServer:
    def __init__(self, base_url: str = "http://localhost:9931/v1", model: str = "local",
                 api_key: str = "", temperature: float = 0.0, timeout: float = 300):
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.api_key = api_key
        self.temperature = temperature
        self.timeout = timeout

    def _request(self, path: str, body: dict | None = None) -> dict:
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        req = urllib.request.Request(f"{self.base_url}{path}", headers=headers,
                                     data=json.dumps(body).encode() if body is not None else None)
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                return json.load(resp)
        except urllib.error.URLError as exc:
            raise ConnectionError(
                f"Can't reach llama serve at {self.base_url} ({exc}). Start it with:\n"
                "  llama serve -hf unsloth/gemma-4-E4B-it-GGUF:Q4_0 --port 9931"
            ) from exc

    def check(self) -> str:
        """Fail fast if the server is down. Returns the id of the loaded model."""
        models = self._request("/models").get("data") or [{}]
        return models[0].get("id", "unknown")

    def chat(self, messages: list[Message], tools: list[dict]) -> Message:
        data = self._request("/chat/completions", {
            "model": self.model,
            "messages": messages,
            "tools": tools,
            "temperature": self.temperature,
        })
        msg = data["choices"][0]["message"]
        return {"role": "assistant", "content": msg.get("content") or "", "tool_calls": msg.get("tool_calls") or []}


def get_model() -> LlamaCppServer:
    return LlamaCppServer(
        base_url=os.environ.get("LLM_BASE_URL", "http://localhost:9931/v1"),
        model=os.environ.get("LLM_MODEL", "local"),
        api_key=os.environ.get("LLM_API_KEY", ""),
        temperature=float(os.environ.get("LLM_TEMPERATURE", "0")),
    )
