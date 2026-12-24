# AI Developer Lesson 1: What Is an LLM?
# Section: Example 11: Spot an answer cut off by max tokens
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

def fake_model(answer, max_tokens):
    words = answer.split()                       # pretend 1 word = 1 token
    if len(words) <= max_tokens:
        return answer, "stop"
    return " ".join(words[:max_tokens]), "length"

answer = "Step 1: Restart the router. Step 2: Wait two minutes. Step 3: Call the help line if the light is red."
for limit in [30, 12]:
    text, reason = fake_model(answer, limit)
    print(f"max_tokens={limit}, finish_reason={reason}: {text}")
