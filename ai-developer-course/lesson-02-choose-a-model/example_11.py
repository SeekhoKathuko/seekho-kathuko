# AI Developer Lesson 2: How to Choose an AI Model
# Section: Example 11: What routing does to the bill
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

requests = 100_000
small_cost, large_cost = 0.031, 1.24      # Rs per request (example)
only_large = requests * large_cost

for rate in (0.10, 0.20, 0.40):
    routed = requests * (small_cost + rate * large_cost)
    print(f"Escalate {rate:.0%}: Rs {routed:,.2f} vs all-large Rs {only_large:,.2f}, "
          f"saving {1 - routed / only_large:.0%}")
