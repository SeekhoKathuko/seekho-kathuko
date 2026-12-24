# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Example 12: chat.py with history
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

from ai_client import ask_ai, AIError
import fake_ai                                     # practice only
fake_ai.plan("Hello Ravi!", "A small piece of text.", "Your name is Ravi.")

def chat(max_turns=10):
    history = []
    print("Practice chat. Type 'reset' to forget, 'quit' to stop.")
    while True:
        text = input("You: ").strip()
        if text.lower() == "quit":
            break
        if text.lower() == "reset":
            history.clear()
            continue
        try:
            answer = ask_ai(text, system="Be brief.", history=history)
        except AIError as err:
            print("AI: sorry, that failed:", err)
            continue
        history += [{"role": "user", "content": text},
                    {"role": "assistant", "content": answer}]
        del history[:-max_turns * 2]               # keep the newest turns
        print(f"AI: {answer}   (history now {len(history)} messages)")

chat()
