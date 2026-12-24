# AI Developer Lesson 4: System Prompts and Roles
# Section: Exercise 3
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/system-prompts-and-roles-make-ai-model.html

RULES = {"Be brief": "Reply in at most 3 sentences.",
         "Be safe": "Never ask for OTP, PIN, CVV or passwords.",
         "Don't make things up": "If it is not in the policy, reply exactly: I don't know."}
for vague, testable in RULES.items():
    print(vague, "->", testable)
