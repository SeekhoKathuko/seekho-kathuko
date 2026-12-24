# AI Developer Lesson 2: How to Choose an AI Model
# Section: Solution 4: Requests within budget
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

BUDGET = 5000                       # Rs per month
per_request = (900 * 80 + 250 * 320) / 1_000_000

max_requests = int(BUDGET // per_request)
print(f"Cost per request: Rs {per_request:.4f}")
print(f"Requests the budget allows: {max_requests:,} a month")
print(f"That is about {max_requests // 30:,} a day")
