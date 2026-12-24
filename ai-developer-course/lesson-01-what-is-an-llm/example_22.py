# AI Developer Lesson 1: What Is an LLM?
# Section: Solution 4
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

def rough_tokens(text):
    return max(1, round(len(text) / 4)) if text else 0

def trim_in_pairs(messages, budget):
    system, middle, question = messages[0], messages[1:-1], messages[-1]
    used = rough_tokens(system["content"]) + rough_tokens(question["content"])
    kept = []
    for i in range(len(middle) - 2, -1, -2):        # newest pair first
        pair = middle[i:i + 2]
        cost = sum(rough_tokens(m["content"]) for m in pair)
        if used + cost > budget:
            break
        kept = pair + kept
        used += cost
    return [system] + kept + [question]

chat = [{"role": "system", "content": "You are a railway enquiry assistant."},
        {"role": "user", "content": "Is train 12627 on time?"},
        {"role": "assistant", "content": "Yes, it is on time."},
        {"role": "user", "content": "Which platform at Bengaluru?"},
        {"role": "assistant", "content": "Platform 5 for now."},
        {"role": "user", "content": "Is there a pantry car?"}]
print([m["content"][:12] for m in trim_in_pairs(chat, budget=30)])
