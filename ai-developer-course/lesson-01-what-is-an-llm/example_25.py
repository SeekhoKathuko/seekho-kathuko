# AI Developer Lesson 1: What Is an LLM?
# Section: Solution 7
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

def room_for_documents(window, reserve, system, history, question):
    return max(0, window - reserve - system - history - question)

print(room_for_documents(16_000, 1_500, 400, 2_300, 80))
print(room_for_documents(4_000, 1_000, 400, 2_900, 80))
