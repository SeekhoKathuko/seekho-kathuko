# AI Developer Lesson 3: Your First AI API Call in Python
# Section: 12. One reusable helper: ask_ai()
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

"""ai_client.py: one safe, reusable way to call an AI model."""
import os
import time
import random
import logging
import fake_ai as requests          # live: import requests

API_URL = os.environ.get("AI_API_URL", "https://api.example-ai.com/v1/chat")
MODEL = os.environ.get("AI_MODEL", "MODEL_NAME")
RETRY = {429, 500, 502, 503, 504}
log = logging.getLogger("ai_client")
usage_total = {"calls": 0, "input_tokens": 0, "output_tokens": 0}

class AIError(Exception):
    """Failed, and retrying will not help (or retries ran out)."""

def read_text(data):
    parts = data.get("output") or []
    text = "".join(p.get("text", "") for p in parts if p.get("type") == "text")
    if not text.strip():
        raise AIError("reply has no text")
    return text.strip()

def ask_ai(prompt, system=None, history=None, max_tokens=300,
           temperature=0.2, tries=4, sleep=time.sleep):
    key = os.environ.get("AI_API_KEY", "").strip()
    if not key:
        raise AIError("AI_API_KEY is not set")
    messages = [{"role": "system", "content": system}] if system else []
    messages += (history or []) + [{"role": "user", "content": prompt}]
    headers = {"Authorization": "Bearer " + key}
    body = {"model": MODEL, "messages": messages,
            "max_tokens": max_tokens, "temperature": temperature}
    for attempt in range(tries):
        retry_after = None
        try:
            r = requests.post(API_URL, headers=headers, json=body, timeout=(5, 60))
        except (requests.Timeout, requests.ConnectionError) as err:
            problem = f"network: {err}"
        else:
            if r.status_code == 200:
                data = r.json()
                for name in ("input_tokens", "output_tokens"):
                    usage_total[name] += data.get("usage", {}).get(name, 0)
                usage_total["calls"] += 1
                return read_text(data)
            if r.status_code not in RETRY:
                raise AIError(f"HTTP {r.status_code}: {r.text[:120]}")
            problem = f"HTTP {r.status_code}"
            retry_after = r.headers.get("Retry-After")
        if attempt == tries - 1:
            raise AIError(f"gave up after {tries} tries ({problem})")
        if retry_after and retry_after.isdigit():
            wait = float(retry_after)
        else:
            wait = random.uniform(0, min(30, 2 ** attempt))
        log.warning("%s; retry %d in %.1f s", problem, attempt + 1, wait)
        sleep(wait)
