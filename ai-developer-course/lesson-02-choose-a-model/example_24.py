# AI Developer Lesson 2: How to Choose an AI Model
# Section: Solution 5: Language-aware router
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

def choose_model(message):
    text = message.lower()
    # Any character outside basic English letters (for example Devanagari or Tamil)
    if any(ord(ch) > 127 for ch in message):
        return "mid-model"
    if len(text) > 500 or "refund" in text or "fraud" in text:
        return "large-model"
    return "small-model"

for m in ["Track order 5521", "मेरा पार्सल कब आएगा?",
          "Refund please, item broken", "Hi, what are your timings?"]:
    print(f"{choose_model(m):<12} <- {m}")
