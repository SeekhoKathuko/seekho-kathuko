# AI Developer Lesson 4: System Prompts and Roles
# Section: Exercise 1
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/system-prompts-and-roles-make-ai-model.html

def make_messages(system_prompt, user_text, history=None):
    messages = [{"role": "system", "content": system_prompt}]
    messages += history or []          # None or an empty list adds nothing
    messages.append({"role": "user", "content": user_text})
    return messages

past = [{"role": "user", "content": "Is train 12623 on time?"},
        {"role": "assistant", "content": "It is running 20 minutes late."}]
print([m["role"] for m in make_messages("You help railway passengers.", "Which platform?", past)])
print([m["role"] for m in make_messages("You help railway passengers.", "Hello")])
