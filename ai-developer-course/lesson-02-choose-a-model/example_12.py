# AI Developer Lesson 2: How to Choose an AI Model
# Section: Example 12: A provider-neutral wrapper
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

import os

# All provider details live in ONE place. Change these, not your app code.
CONFIG = {
    "api_url": os.environ.get("API_URL", "https://example.invalid/v1/chat"),
    "model": os.environ.get("MODEL_NAME", "small-model"),
    "timeout_seconds": 30,
}

def fake_send(url, model, prompt, timeout):
    """Stand-in for a real HTTP call (Lesson 3 replaces this)."""
    return {"text": f"[{model}] reply to: {prompt[:40]}"}

def ask(prompt, model=None):
    """The ONLY function the rest of the app calls."""
    chosen = model or CONFIG["model"]
    reply = fake_send(CONFIG["api_url"], chosen, prompt,
                      CONFIG["timeout_seconds"])
    return reply["text"]

print(ask("Summarise ticket 4471 in one line"))
print(ask("Summarise ticket 4471 in one line", model="large-model"))
