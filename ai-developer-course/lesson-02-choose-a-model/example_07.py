# AI Developer Lesson 2: How to Choose an AI Model
# Section: Example 7: Which labels go wrong
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

from collections import Counter

expected  = ["network", "access", "software", "hardware",
             "network", "access", "hardware", "software"]
predicted = ["network", "access", "software", "hardware",
             "network", "access", "software", "software"]

total = Counter(expected)
right = Counter(e for e, p in zip(expected, predicted) if e == p)

print("Per-label accuracy:")
for label in sorted(total):
    print(f"  {label:<9} {right[label]} of {total[label]}")

print("Mistakes:")
for i, (e, p) in enumerate(zip(expected, predicted), start=1):
    if e != p:
        print(f"  item {i}: expected {e}, model said {p}")
