# AI Developer Lesson 1: What Is an LLM?
# Section: Example 8: Find the paragraphs that answer a question
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

import re
STOP = {"the", "a", "is", "for", "how", "many", "do", "i", "what", "in", "of", "get"}

def words_of(text):
    return set(re.findall(r"[a-z0-9]+", text.lower())) - STOP

policy = [
    "Earned leave: 18 days per year for permanent staff.",
    "Sick leave: 10 days per year. Doctor's note after 2 days in a row.",
    "Travel allowance: Rs 1,200.00 per day in metro cities, Rs 800.00 elsewhere.",
]
question = "How many days of sick leave do I get?"
q = words_of(question)
ranked = sorted(policy, key=lambda p: len(q & words_of(p)), reverse=True)
for p in ranked:
    print(len(q & words_of(p)), "matching words:", p)
