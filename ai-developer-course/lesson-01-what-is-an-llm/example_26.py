# AI Developer Lesson 1: What Is an LLM?
# Section: Solution 8
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

class SpendGuard:
    def __init__(self, limit_rs, price_in=50.00, price_out=200.00):   # example prices
        self.limit, self.price_in, self.price_out, self.spent = limit_rs, price_in, price_out, 0.0

    def allow(self, tokens_in, tokens_out):
        cost = tokens_in / 1e6 * self.price_in + tokens_out / 1e6 * self.price_out
        if self.spent + cost > self.limit:
            return False
        self.spent += cost
        return True

guard = SpendGuard(limit_rs=1.00)
for call in range(1, 4):
    print(call, guard.allow(4_000, 1_000), f"Rs {guard.spent:.2f}")
