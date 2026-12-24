# AI Developer Lesson 2: How to Choose an AI Model
# Section: Real-time scenario 4: Hospital document Q&A on private data, Hyderabad (privacy first)
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

RULES = {"in_india": True, "no_training": True, "max_retention_days": 30}
options = {  # answers from each option's written terms (example)
    "hosted-api-A": {"in_india": False, "no_training": True, "retention_days": 30},
    "hosted-api-B": {"in_india": True, "no_training": True, "retention_days": 0},
    "self-hosted":  {"in_india": True, "no_training": True, "retention_days": 0},
}

def problems(o):
    found = []
    if RULES["in_india"] and not o["in_india"]:
        found.append("data leaves India")
    if RULES["no_training"] and not o["no_training"]:
        found.append("may train on our data")
    if o["retention_days"] > RULES["max_retention_days"]:
        found.append("keeps data too long")
    return found

for name, o in options.items():
    print(f"{name:<13} {', '.join(problems(o)) or 'OK'}")

SERVER, PER_Q = 90_000, 0.45   # Rs: server per month, API per question
print(f"Break-even: {SERVER / PER_Q:,.0f} questions a month")
