# AI Developer Lesson 2: How to Choose an AI Model
# Section: Solution 1: Cost of one request
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

def cost_per_request(input_tokens, output_tokens, input_price, output_price):
    return (input_tokens * input_price + output_tokens * output_price) / 1_000_000

one = cost_per_request(2000, 500, 10, 40)
print(f"One request: Rs {one:.4f}")
print(f"10,000 requests: Rs {one * 10_000:,.2f}")
