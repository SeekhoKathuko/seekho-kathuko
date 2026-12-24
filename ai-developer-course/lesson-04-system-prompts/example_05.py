# AI Developer Lesson 4: System Prompts and Roles
# Section: Example 5: Build few-shot messages for an IT helpdesk
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/system-prompts-and-roles-make-ai-model.html

SYSTEM = "Sort IT tickets. Reply with one label: hardware, account, network, software or other."
EXAMPLES = [("My laptop will not switch on", "hardware"),
            ("Email keeps asking for my password", "account"),
            ("VPN disconnects every 10 minutes", "network")]

def few_shot_messages(system, examples, ticket):
    messages = [{"role": "system", "content": system}]
    for text, label in examples:
        messages.append({"role": "user", "content": text})
        messages.append({"role": "assistant", "content": label})
    messages.append({"role": "user", "content": ticket})   # real question last
    return messages

msgs = few_shot_messages(SYSTEM, EXAMPLES, "Wi-Fi on 3rd floor is very slow")
for m in msgs[1:]:
    print(f'{m["role"]:>9}: {m["content"]}')
