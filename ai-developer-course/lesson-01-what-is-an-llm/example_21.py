# AI Developer Lesson 1: What Is an LLM?
# Section: Solution 3
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

SUGGESTED = {"extract": 0.0, "classify": 0.0, "summarise": 0.2, "reply": 0.4, "brainstorm": 0.9}

def suggest_temperature(task):
    return SUGGESTED.get(task, 0.3)          # safe middle default

for task in ["extract", "brainstorm", "translate"]:
    print(task, "->", suggest_temperature(task))
