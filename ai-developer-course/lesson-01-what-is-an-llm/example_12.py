# AI Developer Lesson 1: What Is an LLM?
# Section: Example 9: See how temperature reshapes the chances
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

import math
# Made-up scores for the next word after "Thank you for shopping with us. Have a ..."
scores = {"great": 4.0, "nice": 3.5, "wonderful": 2.5, "blessed": 1.5, "banana": -2.0}

def probabilities(scores, temperature):
    exps = {w: math.exp(s / temperature) for w, s in scores.items()}
    total = sum(exps.values())
    return {w: e / total for w, e in exps.items()}

for t in [0.2, 1.0, 1.8]:
    probs = probabilities(scores, t)
    print(f"T={t}: " + ", ".join(f"{w} {p:.1%}" for w, p in probs.items()))
