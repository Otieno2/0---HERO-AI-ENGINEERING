from __future__ import annotations

import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def chat(system: str, user: str, *, model: str | None = None, host: str | None = None,
         timeout: float = 90.0, temperature: float = 0.1) -> str:
    """Call a local Ollama chat endpoint using the standard library.

    This helper makes a network request only when explicitly called. It never
    sends data to a hosted provider by default.
    """
    selected_model = model or os.getenv("HERO_CHAT_MODEL")
    if not selected_model:
        raise RuntimeError("Set HERO_CHAT_MODEL or pass --model before using Ollama")
    base = (host or os.getenv("OLLAMA_HOST") or "http://127.0.0.1:11434").rstrip("/")
    payload = {
        "model": selected_model,
        "stream": False,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        "options": {"temperature": temperature},
    }
    request = Request(
        f"{base}/api/chat",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urlopen(request, timeout=timeout) as response:
            result = json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:500]
        raise RuntimeError(f"Ollama returned HTTP {exc.code}: {detail}") from exc
    except URLError as exc:
        raise RuntimeError(f"Could not reach Ollama at {base}: {exc.reason}") from exc
    message = result.get("message", {})
    content = message.get("content")
    if not isinstance(content, str) or not content.strip():
        raise RuntimeError("Ollama response did not contain message.content")
    return content.strip()
