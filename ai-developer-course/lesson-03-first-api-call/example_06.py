# AI Developer Lesson 3: Your First AI API Call in Python
# Section: 5. Your first call, on a practice server
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

"""fake_ai.py: a pretend AI provider for offline practice.
Use: import fake_ai as requests    (to go live: import requests)"""
import json as _json

KEY = "sk-practice-1234"
MESSAGES = {400: "Bad request", 401: "Invalid API key", 403: "Not allowed",
            429: "Rate limit reached", 500: "Server error", 503: "Overloaded"}
_plan, calls = [], 0

class RequestException(Exception): pass
class Timeout(RequestException): pass
class ConnectionError(RequestException): pass

class Response:
    def __init__(self, code, data, headers=None):
        self.status_code, self.headers = code, headers or {}
        self.ok = code < 400
        self.text = _json.dumps(data)
    def json(self):
        return _json.loads(self.text)

def plan(*steps):
    """The next calls act out these steps, in order: a status code
    such as 429, "timeout", "connection", or the answer text."""
    _plan.extend(steps)

def post(url, headers=None, json=None, timeout=None):
    global calls
    calls += 1
    step = _plan.pop(0) if _plan else "Practice answer."
    if step == "timeout":
        raise Timeout(f"Read timed out (timeout={timeout})")
    if step == "connection":
        raise ConnectionError("Failed to establish a new connection")
    if (headers or {}).get("Authorization") != "Bearer " + KEY:
        step = 401
    if isinstance(step, int):
        extra = {"Retry-After": "3"} if step == 429 else {}
        error = {"error": {"code": step, "message": MESSAGES.get(step, "Error")}}
        return Response(step, error, extra)
    words = sum(len(m["content"].split()) for m in json["messages"])
    return Response(200, {"id": f"resp_{calls:03d}",
                          "output": [{"type": "text", "text": step}],
                          "usage": {"input_tokens": words + 5,
                                    "output_tokens": len(step.split()) + 1}})
