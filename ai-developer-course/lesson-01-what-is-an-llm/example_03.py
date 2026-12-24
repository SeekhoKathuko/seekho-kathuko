# AI Developer Lesson 1: What Is an LLM?
# Section: Example 3: See why Indian scripts cost more
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

for language, text in {"English": "Where is my order?",
                       "Hindi": "मेरा ऑर्डर कहाँ है?",
                       "Tamil": "என் ஆர்டர் எங்கே?"}.items():
    chars = len(text)
    size = len(text.encode("utf-8"))
    print(f"{language:8s} characters {chars:2d}, UTF-8 bytes {size:2d}")
