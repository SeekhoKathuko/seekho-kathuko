# AI Developer Lesson 2: How to Choose an AI Model
# Section: Example 8: The cheapest model that passes
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

# 50-item test results (example numbers): name, correct, cost in Rs
results = [("small-model", 44, 0.40), ("mid-model", 47, 3.20), ("large-model", 48, 16.00)]
TARGET = 0.90

for name, correct, cost in results:
    verdict = "PASS" if correct / 50 >= TARGET else "fail"
    print(f"{name:<12} {correct / 50:.0%}  Rs {cost / correct:.4f} per correct  {verdict}")

passing = [r for r in results if r[1] / 50 >= TARGET]
print("Cheapest that passes:", min(passing, key=lambda r: r[2])[0])
