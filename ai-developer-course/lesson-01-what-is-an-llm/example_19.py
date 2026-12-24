# AI Developer Lesson 1: What Is an LLM?
# Section: Solution 1
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

def rough_tokens(text):
    return max(1, round(len(text) / 4)) if text else 0

chat = [
    {"role": "system", "content": "You help Class 10 students in Nagpur with maths."},
    {"role": "user", "content": "Explain the Pythagoras theorem with one example."},
]
print("About", sum(rough_tokens(m["content"]) for m in chat), "tokens")
