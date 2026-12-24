# AI Developer Lesson 2: How to Choose an AI Model
# Section: Example 9: A rule-based router
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

HARD_WORDS = ("refund", "legal", "complaint", "fraud", "court")

def choose_model(message):
    text = message.lower()
    if len(text) > 600 or any(word in text for word in HARD_WORDS):
        return "large-model"
    return "small-model"

for m in ["What time does the Andheri branch open?",
          "I want a refund, the parcel was damaged.",
          "Change my address to pin code 411014."]:
    print(f"{choose_model(m):<12} <- {m}")
