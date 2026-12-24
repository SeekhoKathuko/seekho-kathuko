# AI Developer Lesson 1: What Is an LLM?
# Section: Solution 6
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

SAFETY = {"mostly English": 1.0, "mostly Indian script": 3.5}   # example multipliers

def safety_multiplier(text):
    non_ascii = sum(1 for ch in text if not ch.isascii())
    return SAFETY["mostly Indian script" if non_ascii > len(text) / 2 else "mostly English"]

for msg in ["Where is my order?", "என் ஆர்டர் எங்கே?"]:
    print(msg, "->", safety_multiplier(msg))
