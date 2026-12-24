# AI Developer Lesson 2: How to Choose an AI Model
# Section: Example 2: Comparing three model sizes
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

def cost_per_request(i, o, ip, op):
    return (i * ip + o * op) / 1_000_000

# Example prices for practice (Rs per million tokens): (input, output)
models = {
    "small-model": (10, 40),
    "mid-model":   (80, 320),
    "large-model": (400, 1600),
}

requests_per_month = 50_000
input_tokens, output_tokens = 1500, 400

print(f"{'Model':<12} {'Per request':>12} {'Per month':>14}")
for name, (ip, op) in models.items():
    one = cost_per_request(input_tokens, output_tokens, ip, op)
    month = one * requests_per_month
    print(f"{name:<12} {'Rs ' + format(one, '.4f'):>12} {'Rs ' + format(month, ',.2f'):>14}")
