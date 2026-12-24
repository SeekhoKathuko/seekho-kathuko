# AI Developer Lesson 1: What Is an LLM?
# Section: Example 4: Price one request, then a month of them
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

# EXAMPLE NUMBERS FOR PRACTICE ONLY
PRICE_IN = 50.00    # Rs per 1,000,000 input tokens
PRICE_OUT = 200.00  # Rs per 1,000,000 output tokens

def cost(tokens_in, tokens_out):
    return tokens_in / 1_000_000 * PRICE_IN + tokens_out / 1_000_000 * PRICE_OUT

one = cost(1_200, 300)
padded = cost(7_200, 300)    # same task with an unneeded 6,000-token document
print(f"One request: Rs {one:.4f}")
print(f"30,000 requests a month: Rs {one * 30_000:,.2f}")
print(f"Padded: Rs {padded:.4f}, {padded / one:.1f} times the cost")
