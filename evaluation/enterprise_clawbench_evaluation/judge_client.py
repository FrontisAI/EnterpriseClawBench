from __future__ import annotations

import json
import urllib.error
import urllib.request
from typing import Any


def normalize_openai_base_url(base_url: str) -> str:
    url = str(base_url or "").strip().rstrip("/")
    if not url:
        return "https://www.dmxapi.cn/v1"
    if url.endswith("/chat/completions"):
        return url[: -len("/chat/completions")]
    if url.endswith("/v1"):
        return url
    return url + "/v1"


def normalize_model_name(model: str) -> str:
    aliases = {
        "sonnet-4.6": "claude-sonnet-4-6",
        "sonnet-4.5": "claude-sonnet-4-5",
        "haiku-4.5": "claude-haiku-4-5",
        "opus-4.6": "claude-opus-4-6",
    }
    value = str(model or "").strip()
    return aliases.get(value, value)


def call_openai_compatible_chat(
    *,
    api_key: str,
    base_url: str,
    model: str,
    prompt: str,
    image_data_urls: list[str] | None = None,
    max_tokens: int = 1024,
    timeout: float = 180.0,
) -> dict[str, Any]:
    content: list[dict[str, Any]] = [{"type": "text", "text": prompt}]
    for data_url in image_data_urls or []:
        content.append({"type": "image_url", "image_url": {"url": data_url}})
    payload = {
        "model": normalize_model_name(model),
        "messages": [{"role": "user", "content": content if image_data_urls else prompt}],
        "temperature": 0,
        "max_tokens": max_tokens,
    }
    endpoint = normalize_openai_base_url(base_url) + "/chat/completions"
    request = urllib.request.Request(
        endpoint,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = response.read().decode("utf-8", errors="replace")
            try:
                raw = json.loads(body)
            except Exception as exc:
                return {
                    "success": False,
                    "error": f"non_json_response:{type(exc).__name__}: {exc}",
                    "response_excerpt": body[:2000],
                    "endpoint": endpoint,
                }
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")[:2000]
        return {"success": False, "error": f"HTTP {exc.code}: {body}", "endpoint": endpoint}
    except Exception as exc:
        return {"success": False, "error": f"{type(exc).__name__}: {exc}", "endpoint": endpoint}
    try:
        answer = raw["choices"][0]["message"]["content"]
    except Exception as exc:
        return {"success": False, "error": f"malformed_response:{type(exc).__name__}: {exc}", "raw": raw}
    return {"success": True, "answer": answer, "raw": raw}
