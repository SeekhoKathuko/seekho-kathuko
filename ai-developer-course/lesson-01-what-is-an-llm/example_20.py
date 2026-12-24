# AI Developer Lesson 1: What Is an LLM?
# Section: Solution 2
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

PRICE_IN, PRICE_OUT = 50.00, 200.00   # Rs per million tokens, example numbers

def cost(tokens_in, tokens_out):
    return tokens_in / 1e6 * PRICE_IN + tokens_out / 1e6 * PRICE_OUT

one = cost(2_000, 500)
print(f"One request: Rs {one:.2f}. 500 requests: Rs {one * 500:,.2f}")
