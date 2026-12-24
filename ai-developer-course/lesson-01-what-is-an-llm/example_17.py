# AI Developer Lesson 1: What Is an LLM?
# Section: Debugging walkthrough
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

def rough_tokens(text):
    return max(1, round(len(text) / 4)) if text else 0

def trim_history(messages, budget):
    used = 0
    kept = []
    for m in reversed(messages):
        cost = rough_tokens(m.content)
        if used + cost > budget:
            break
        kept.append(m)
        used += cost
    kept.reverse()
    return kept

history = [
    {"role": "system", "content": "You are a helpful railway assistant."},
    {"role": "user", "content": "Is the Chennai Mail late?"},
]
print(trim_history(history, budget=50))
