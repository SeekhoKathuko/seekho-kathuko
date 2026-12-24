# AI Developer Lesson 1: What Is an LLM?
# Section: Example 7: Trim chat history to a token budget
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

def rough_tokens(text):
    return max(1, round(len(text) / 4)) if text else 0

def trim_history(messages, budget):
    system, used, kept = messages[0], rough_tokens(messages[0]["content"]), []
    for m in reversed(messages[1:]):              # newest first
        cost = rough_tokens(m["content"])
        if used + cost > budget:
            break
        kept.insert(0, m)                         # keep time order
        used += cost
    return [system] + kept, used

chat = [
    {"role": "system", "content": "You are a polite railway enquiry assistant."},
    {"role": "user", "content": "Is train 12627 running today?"},
    {"role": "assistant", "content": "Yes, it is running and on time."},
    {"role": "user", "content": "Which platform at Bengaluru?"},
    {"role": "assistant", "content": "Platform 5 for now. Please check the board."},
    {"role": "user", "content": "Is there a pantry car?"},
]
trimmed, used = trim_history(chat, budget=30)
for m in trimmed:
    print(f"{m['role']:9s} {m['content']}")
print("Tokens used:", used)
