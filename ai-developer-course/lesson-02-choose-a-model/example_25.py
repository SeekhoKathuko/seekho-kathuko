# AI Developer Lesson 2: How to Choose an AI Model
# Section: Solution 6: Break-even escalation
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

small, large, mid = 0.031, 1.24, 0.248     # Rs per request

print(f"Break-even escalation rate: {(mid - small) / large:.1%}")
for rate in (0.10, 0.15, 0.25):
    routed = small + rate * large
    print(f"{rate:.0%}: Rs {routed:.4f} -> {'router' if routed < mid else 'mid-model'} cheaper")
