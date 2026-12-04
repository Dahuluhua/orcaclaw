from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class SimpleLLM:
    def __init__(self, model: str, api_key: str, *, base_url: str = "", timeout_seconds: int = 300) -> None:
        self.model = model
        self.api_key = api_key
        self.base_url = base_url
        self.timeout_seconds = timeout_seconds
        self._client = None

    def _get_client(self):
        if self._client is None:
            from openai import OpenAI
            kwargs = {"api_key": self.api_key, "timeout": self.timeout_seconds}
            if self.base_url:
                kwargs["base_url"] = self.base_url
            self._client = OpenAI(**kwargs)
        return self._client

    def complete_json(self, system_prompt: str, user_prompt: str) -> dict[str, Any]:
        client = self._get_client()
        resp = client.chat.completions.create(
            model=self.model,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )
        content = resp.choices[0].message.content or "{}"
        return json.loads(content)


def load_prompt(prompt_dir: str, filename: str) -> str:
    path = Path(prompt_dir) / filename
    return path.read_text(encoding="utf-8")
