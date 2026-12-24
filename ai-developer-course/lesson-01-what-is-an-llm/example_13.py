# AI Developer Lesson 1: What Is an LLM?
# Section: Example 10: Sample 1,000 picks at each temperature
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

import math, random
scores = {"great": 4.0, "nice": 3.5, "wonderful": 2.5, "blessed": 1.5, "banana": -2.0}

def probabilities(scores, temperature):
    exps = {w: math.exp(s / temperature) for w, s in scores.items()}
    total = sum(exps.values())
    return {w: e / total for w, e in exps.items()}

for t in [0.2, 1.0, 1.8]:
    rng = random.Random(7)                       # fixed seed: repeatable demo
    probs = probabilities(scores, t)
    picks = rng.choices(list(probs), weights=list(probs.values()), k=1000)
    print(f"T={t}:", {w: picks.count(w) for w in scores})
