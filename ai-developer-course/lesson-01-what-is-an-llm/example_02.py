# AI Developer Lesson 1: What Is an LLM?
# Section: Example 2: Estimate tokens for help desk messages
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

def rough_tokens(text):
    """APPROXIMATE count for English: about 4 characters per token."""
    return max(1, round(len(text) / 4)) if text else 0

for s in ["Hi",
          "Please reset my VPN password.",
          "The 3rd floor printer in the Pune office shows error E-204 again."]:
    print(f"{len(s):3d} characters -> about {rough_tokens(s):2d} tokens")
