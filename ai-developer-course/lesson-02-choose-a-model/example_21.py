# AI Developer Lesson 2: How to Choose an AI Model
# Section: Solution 2: Within 2 seconds?
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

def total_reply_time(ttft, output_tokens, tokens_per_second):
    return ttft + output_tokens / tokens_per_second

LIMIT = 2.0
models = {"model-A": (0.4, 80), "model-B": (1.2, 120), "model-C": (0.8, 50)}
for name, (ttft, tps) in models.items():
    t = total_reply_time(ttft, 100, tps)
    print(f"{name}: {t:.2f} s -> {'OK' if t <= LIMIT else 'too slow'}")
