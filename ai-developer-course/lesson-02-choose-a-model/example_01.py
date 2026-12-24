# AI Developer Lesson 2: How to Choose an AI Model
# Section: Example 1: Cost of one request in Python
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

INPUT_PRICE = 80.0     # example: Rs per million input tokens
OUTPUT_PRICE = 320.0   # example: Rs per million output tokens

def cost_per_request(input_tokens, output_tokens, input_price, output_price):
    return (input_tokens * input_price + output_tokens * output_price) / 1_000_000

one = cost_per_request(1200, 300, INPUT_PRICE, OUTPUT_PRICE)
print(f"One request costs Rs {one:.4f}")
print(f"1,000 requests cost Rs {one * 1000:,.2f}")
