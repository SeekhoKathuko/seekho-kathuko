# AI Developer Lesson 1: What Is an LLM?
# Section: Example 6: Check whether a request fits
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

def rough_tokens(text):
    return max(1, round(len(text) / 4)) if text else 0

WINDOW, RESERVE = 8_000, 1_000     # example numbers for practice

parts = {
    "system prompt": rough_tokens("Summarise IT tickets for the Pune desk. " * 3),
    "history": rough_tokens("Earlier message about the printer. " * 40),
    "manual": rough_tokens("Printer guide: error codes and fixes. " * 800),
    "answer reserve": RESERVE,
}
total = sum(parts.values())
print(parts)
print(f"Total {total:,} of {WINDOW:,}: fits = {total <= WINDOW}")
