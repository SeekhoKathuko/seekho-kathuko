# AI Developer Lesson 1: What Is an LLM?
# Section: Example 5: Build a messages list and resend history
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

history = [{"role": "system", "content": "You are the help desk of Lakshmi Stores. Be brief."}]

def send(user_text, fake_reply):
    history.append({"role": "user", "content": user_text})
    print(f"Sending {len(history)} messages; roles: {[m['role'] for m in history]}")
    history.append({"role": "assistant", "content": fake_reply})

send("What time do you open on Sunday?", "9 am to 1 pm.")
send("And on Monday?", "9 am to 9 pm.")
