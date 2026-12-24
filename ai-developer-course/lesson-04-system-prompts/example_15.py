# AI Developer Lesson 4: System Prompts and Roles
# Section: Real-time scenario 3: HR leave assistant that must say "I don't know"
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/system-prompts-and-roles-make-ai-model.html

FALLBACK = "I don't know. Please contact HR on extension 4455."
SYSTEM = f"""You answer leave questions for Sunrise Hospital staff.
Answer only from the policy inside <policy> tags and cite it, like (Section 2.1).
If the answer is not in the policy, reply exactly: {FALLBACK}"""

cases = [  # question, answer in policy?, reply recorded in a test run
    ("Casual leaves per year?", True, "You get 12 casual leaves (Section 2.1)."),
    ("Diwali bonus this year?", False, "It is usually one month of salary."),
    ("Leave for my sister's wedding?", False, FALLBACK),
    ("Sick leaves for nurses?", True, "I think around 10 days."),
]

def check(in_policy, reply):
    if not in_policy:
        return "PASS" if reply == FALLBACK else "FAIL: guessed"
    return "PASS" if "(Section" in reply else "FAIL: no section cited"

for question, in_policy, reply in cases:
    print(f"{check(in_policy, reply):<22} | {question}")
