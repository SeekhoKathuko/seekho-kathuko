# AI Developer Lesson 1: What Is an LLM?
# Section: 12. Mini project: help desk request planner
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

import json

WINDOW, RESERVE = 1_000, 300              # example numbers, tiny on purpose
PRICE_IN, PRICE_OUT = 50.00, 200.00       # Rs per million tokens, example numbers
PROFILES = {"summarise": {"temperature": 0.2, "max_tokens": 200},
            "classify": {"temperature": 0.0, "max_tokens": 5}}
SYSTEM = "You are the Pune IT help desk assistant. Use only the emails given."

def rough_tokens(text):
    return max(1, round(len(text) / 4)) if text else 0

def plan_request(task, emails):
    settings = PROFILES[task]
    emails = [e for e in emails if not e.lower().startswith("any update")]  # drop nudges
    limit = WINDOW - RESERVE - 10                  # 10 tokens for the task label
    used = rough_tokens(SYSTEM) + rough_tokens(emails[0])
    newest = []
    for text in reversed(emails[1:]):
        cost = rough_tokens(text) + 2              # + 2 for the --- separator
        if used + cost > limit:
            break
        newest.insert(0, text)
        used += cost
    user = f"Task: {task}\n" + "\n---\n".join([emails[0]] + newest)
    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": user}]
    tokens_in = sum(rough_tokens(m["content"]) for m in messages)
    report = {"emails_kept": len(newest) + 1,
              "tokens_in": tokens_in,
              "fits": tokens_in + RESERVE <= WINDOW,
              "max_cost_rs": round(tokens_in / 1e6 * PRICE_IN
                                   + settings["max_tokens"] / 1e6 * PRICE_OUT, 4)}
    return {"model": "MODEL_NAME", "messages": messages, **settings}, report

emails = ["3rd floor printer shows error E-204. Payroll printouts are stuck.",
          "Please restart the printer and tell us if the error stays.",
          "Restarted twice. E-204 is still there."]
emails += ["Any update? Payroll is waiting."] * 50
emails += [f"Engineer visit {n}: cleaned tray sensor, error came back." for n in range(1, 60)]

body, report = plan_request("summarise", emails)
print(json.dumps(report))
print(body["messages"][1]["content"][:140])
