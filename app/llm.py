"""Tiny client for any OpenAI-compatible chat API (Gemini, Groq, OpenAI, Ollama...)."""
import base64
import json
import re
import time

import httpx

from . import config


class LLMError(Exception):
    pass


def _chat(messages, model, max_tokens=2500):
    if not config.LLM_API_KEY:
        raise LLMError("LLM_API_KEY is not set (see .env.example)")
    url = config.LLM_BASE_URL.rstrip("/") + "/chat/completions"
    payload = {"model": model, "messages": messages, "temperature": 0, "max_tokens": max_tokens}
    headers = {"Authorization": f"Bearer {config.LLM_API_KEY}"}
    last = "unknown error"
    for attempt in range(3):
        try:
            r = httpx.post(url, json=payload, headers=headers, timeout=90)
            if r.status_code in (429, 500, 502, 503, 504):
                last = f"HTTP {r.status_code}"
                time.sleep(2 ** attempt)
                continue
            r.raise_for_status()
            return r.json()["choices"][0]["message"]["content"] or ""
        except (httpx.HTTPError, KeyError, IndexError, ValueError) as e:
            last = str(e)
            time.sleep(1)
    raise LLMError(f"LLM request failed: {last}")


def chat_json(system: str, user: str) -> dict:
    text = _chat([{"role": "system", "content": system}, {"role": "user", "content": user}],
                 config.LLM_MODEL)
    text = re.sub(r"^```(?:json)?|```$", "", text.strip(), flags=re.M).strip()
    start, end = text.find("{"), text.rfind("}")
    if start < 0 or end < 0:
        raise LLMError("LLM did not return JSON")
    try:
        return json.loads(text[start:end + 1])
    except json.JSONDecodeError as e:
        raise LLMError(f"LLM returned invalid JSON: {e}") from e


def describe_image(png: bytes, prompt: str) -> str:
    b64 = base64.b64encode(png).decode()
    msg = [{"role": "user", "content": [
        {"type": "text", "text": prompt},
        {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{b64}"}}]}]
    return _chat(msg, config.VISION_MODEL, max_tokens=3000).strip()
