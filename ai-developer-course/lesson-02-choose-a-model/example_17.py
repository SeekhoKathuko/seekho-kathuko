# AI Developer Lesson 2: How to Choose an AI Model
# Section: Debugging walkthrough: a cost report that crashes
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

# usage.csv was read as text, so every value is a string
row = {"date": "2026-12-01", "input_tokens": "1200", "output_tokens": "300"}

INPUT_PRICE = 80.0
OUTPUT_PRICE = 320.0

cost = (row["input_tokens"] * INPUT_PRICE
        + row["output_tokens"] * OUTPUT_PRICE) / 1_000_000
print(f"Cost on {row['date']}: Rs {cost:.4f}")
