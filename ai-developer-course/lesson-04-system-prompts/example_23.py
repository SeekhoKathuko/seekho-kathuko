# AI Developer Lesson 4: System Prompts and Roles
# Section: Exercise 4
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/system-prompts-and-roles-make-ai-model.html

ALLOWED = {"hardware", "account", "network", "software", "other"}

def few_shot_messages(system, examples, ticket):
    bad = [label for _, label in examples if label not in ALLOWED]
    if bad:
        raise ValueError(f"Unknown label(s): {bad}")
    messages = [{"role": "system", "content": system}]
    for text, label in examples:
        messages += [{"role": "user", "content": text}, {"role": "assistant", "content": label}]
    return messages + [{"role": "user", "content": ticket}]

try:
    few_shot_messages("Sort tickets.", [("mouse broken", "Hardware ")], "VPN down")
except ValueError as err:
    print("Error:", err)
