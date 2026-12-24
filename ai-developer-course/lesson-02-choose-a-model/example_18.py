# AI Developer Lesson 2: How to Choose an AI Model
# Section: Debugging walkthrough: a cost report that crashes
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

row = {"date": "2026-12-01", "input_tokens": "1200", "output_tokens": "300"}

INPUT_PRICE = 80.0
OUTPUT_PRICE = 320.0

input_tokens = int(row["input_tokens"])     # "1200" -> 1200
output_tokens = int(row["output_tokens"])   # "300"  -> 300

cost = (input_tokens * INPUT_PRICE + output_tokens * OUTPUT_PRICE) / 1_000_000
print(f"Cost on {row['date']}: Rs {cost:.4f}")
