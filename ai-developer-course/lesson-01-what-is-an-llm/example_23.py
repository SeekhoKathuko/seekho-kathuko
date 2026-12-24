# AI Developer Lesson 1: What Is an LLM?
# Section: Solution 5
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

responses = [
    {"id": "T-101", "finish_reason": "stop"},
    {"id": "T-102", "finish_reason": "length"},
    {"id": "T-103", "finish_reason": "stop"},
    {"id": "T-104", "finish_reason": "length"},
]
retry = [r["id"] for r in responses if r["finish_reason"] == "length"]
print("Retry with a larger max_tokens:", retry)
