# AI Developer Lesson 2: How to Choose an AI Model
# Section: Example 3: How much a shorter prompt saves
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

def cost_per_request(i, o, ip, op):
    return (i * ip + o * op) / 1_000_000

ip, op = 400, 1600          # large model, example prices for practice
requests_per_month = 50_000

before = cost_per_request(3000, 400, ip, op) * requests_per_month
after = cost_per_request(1200, 400, ip, op) * requests_per_month

print(f"Long prompt (3,000 input tokens):  Rs {before:,.2f} a month")
print(f"Trimmed prompt (1,200 tokens):     Rs {after:,.2f} a month")
print(f"Saving: Rs {before - after:,.2f} ({(before - after) / before:.0%})")
