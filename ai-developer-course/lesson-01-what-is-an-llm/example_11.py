# AI Developer Lesson 1: What Is an LLM?
# Section: Real-time scenario 3: HR policy chatbot invents answers, fixed with grounding
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

import re
POLICY = {
    "P1": "Earned leave: 18 days per year for permanent staff.",
    "P2": "Sick leave: 10 days per year. Doctor's note after 2 days in a row.",
    "P3": "Maternity leave: 26 weeks of paid leave for eligible employees.",
}
STOP = {"the", "a", "is", "how", "many", "of", "can", "i", "take", "do", "there"}

def words_of(text):
    return set(re.findall(r"[a-z0-9]+", text.lower())) - STOP

def grounded_prompt(question):
    q = words_of(question)
    found = [f"[{pid}] {t}" for pid, t in POLICY.items() if len(q & words_of(t)) >= 2]
    sources = "\n".join(found) or "(no matching policy text)"
    return ("Answer ONLY from the policy text. Cite the id, like [P2]. If the answer is not there, "
            "reply: I could not find this in the HR policy.\n\nPolicy text:\n" + sources +
            "\n\nQuestion: " + question)

def is_grounded(answer, prompt):
    if answer.startswith("I could not find this"):
        return True
    cited = set(re.findall(r"\[(P\d+)\]", answer))
    sent = set(re.findall(r"\[(P\d+)\]", prompt))
    return bool(cited) and cited <= sent

prompt = grounded_prompt("How many weeks of maternity leave can I take?")
print(prompt.split("Policy text:")[1])
for reply in ["You get 26 weeks of paid leave [P3].", "You get 12 weeks.", "26 weeks [P9]."]:
    print(f"{reply!r:40} grounded: {is_grounded(reply, prompt)}")
print(grounded_prompt("Is there a gym benefit?").split("Policy text:")[1])
