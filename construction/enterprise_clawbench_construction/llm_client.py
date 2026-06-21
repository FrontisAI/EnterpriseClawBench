from __future__ import annotations

import json
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Any


@dataclass
class OpenAICompatibleChatClient:
    """Minimal OpenAI-compatible chat client used by construction stages.

    The release construction package must stay self-contained, so this adapter
    intentionally avoids importing the source FrontisBench pipeline client.
    """

    api_key: str
    base_url: str
    timeout: float = 120.0

    def complete(
        self,
        model: str,
        prompt: str,
        *,
        max_tokens: int,
        system: str | None = None,
        prompt_version: int | None = None,
        validate_json: bool = False,
    ) -> str:
        del prompt_version
        messages: list[dict[str, str]] = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})
        payload: dict[str, Any] = {
            "model": model,
            "messages": messages,
            "temperature": 0,
            "max_tokens": max_tokens,
        }
        endpoint = self.base_url.rstrip("/") + "/chat/completions"
        request = urllib.request.Request(
            endpoint,
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                data = json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")[:1000]
            raise RuntimeError(f"HTTP {exc.code}: {body}") from exc
        content = str(data["choices"][0]["message"]["content"] or "")
        if validate_json:
            json.loads(_extract_json_object(content))
        return content


def _extract_json_object(text: str) -> str:
    stripped = str(text or "").strip()
    if stripped.startswith("{") and stripped.endswith("}"):
        return stripped
    start = stripped.find("{")
    end = stripped.rfind("}")
    if start < 0 or end < start:
        raise ValueError("response does not contain a JSON object")
    return stripped[start : end + 1]
