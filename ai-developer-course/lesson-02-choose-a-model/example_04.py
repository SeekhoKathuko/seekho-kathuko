# AI Developer Lesson 2: How to Choose an AI Model
# Section: Example 4: Total reply time for two models
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

def total_reply_time(ttft_seconds, output_tokens, tokens_per_second):
    """Time until the LAST word appears: wait for the first token,
    then the rest stream at a steady speed."""
    return ttft_seconds + output_tokens / tokens_per_second

# Example numbers for practice
fast = total_reply_time(ttft_seconds=0.3, output_tokens=60, tokens_per_second=150)
slow = total_reply_time(ttft_seconds=1.5, output_tokens=60, tokens_per_second=40)
print(f"Small fast model: first word after 0.3 s, finished after {fast:.2f} s")
print(f"Large slow model: first word after 1.5 s, finished after {slow:.2f} s")
