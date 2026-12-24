# AI Developer Lesson 2: How to Choose an AI Model
# Section: Real-time scenario 3: Railway enquiry voice assistant (speed first)
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

BUDGET = 1.5                               # seconds of silence callers accept
FIXED = 0.40 + 0.10 + 0.25                 # speech to text + network + text to speech
ttft = {"small-model": 0.30, "mid-model": 0.65,
        "large-model": 1.40, "reasoning-model": 4.50}   # measured medians (example)

print(f"Time left for the model: {BUDGET - FIXED:.2f} s")
for name, t in ttft.items():
    heard = FIXED + t
    print(f"{name:<16} first word heard after {heard:.2f} s -> "
          f"{'fits' if heard <= BUDGET else 'too slow'}")
