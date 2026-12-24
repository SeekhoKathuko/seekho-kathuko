# AI Developer Lesson 1: What Is an LLM?
# Section: Real-time scenario 4: Marketing wants variety, legal wants steadiness
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

# Example values for practice. Check your provider's allowed ranges.
PROFILES = {
    "legal_clause_check": {"temperature": 0.0, "max_tokens": 400},
    "invoice_extraction": {"temperature": 0.0, "max_tokens": 150},
    "customer_reply":     {"temperature": 0.4, "max_tokens": 250},
    "ad_taglines":        {"temperature": 0.9, "max_tokens": 200, "top_p": 0.95},
}

def settings_for(task):
    if task not in PROFILES:
        raise ValueError(f"No profile for {task!r}. Agree one with the team first.")
    return PROFILES[task]

for task in ["legal_clause_check", "ad_taglines"]:
    print(task, "->", settings_for(task))
try:
    settings_for("press_release")
except ValueError as error:
    print("Error:", error)
