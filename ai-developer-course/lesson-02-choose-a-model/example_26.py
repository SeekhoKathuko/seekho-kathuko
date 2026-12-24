# AI Developer Lesson 2: How to Choose an AI Model
# Section: Solution 7: Per-label pass rule
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

from collections import Counter

expected = ["urgent", "normal", "normal", "urgent", "normal", "urgent"]
runs = {  # name: (test cost in Rs, answers)
    "small-model": (0.05, ["urgent"] + ["normal"] * 5),
    "mid-model":   (0.36, ["urgent", "urgent", "normal", "urgent", "normal", "urgent"]),
    "large-model": (1.86, expected),
}

def per_label(answers):
    total = Counter(expected)
    right = Counter(e for e, a in zip(expected, answers) if e == a)
    return {label: right[label] / total[label] for label in sorted(total)}

ok = []
for name, (cost, answers) in runs.items():
    scores = per_label(answers)
    passed = all(v >= 0.6 for v in scores.values())
    print(name, {k: f"{v:.0%}" for k, v in scores.items()}, "PASS" if passed else "fail")
    if passed:
        ok.append((cost, name))
print("Choose:", min(ok)[1])
