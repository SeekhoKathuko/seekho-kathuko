# AI Developer Lesson 2: How to Choose an AI Model
# Section: Full solution
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

# Lakshmi Stores order bot: model chooser (example numbers)
MIN_ACC, MAX_TTFT, BUDGET = 0.90, 1.0, 8_000
MESSAGES, IN_TOK, OUT_TOK = 90_000, 700, 120

expected = ["order", "question", "cancel", "order", "complaint",
            "question", "cancel", "order", "question", "complaint"]
small_answers = expected[:9] + ["cancel"]          # one mistake
candidates = {  # name: (input price, output price, timings, answers)
    "small-model": (10, 40, [0.35, 0.30, 0.41, 0.33, 0.38], small_answers),
    "mid-model":   (80, 320, [0.62, 0.70, 0.66, 0.59, 0.81], expected),
    "large-model": (400, 1600, [1.30, 1.10, 1.25, 1.42, 1.18], expected),
}

def median(values):
    s, mid = sorted(values), len(values) // 2
    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2

passing = []
for name, (ip, op, times, answers) in candidates.items():
    acc = sum(a == e for a, e in zip(answers, expected)) / len(expected)
    ttft = median(times)
    cost = (IN_TOK * ip + OUT_TOK * op) / 1_000_000 * MESSAGES
    fails = [rule for rule, bad in (("accuracy", acc < MIN_ACC),
             ("speed", ttft > MAX_TTFT), ("budget", cost > BUDGET)) if bad]
    if not fails:
        passing.append((cost, name))
    print(f"{name:<12} {acc:4.0%} {ttft:5.2f} s  Rs {cost:>9,.2f}  "
          f"{'PASS' if not fails else 'fails ' + ', '.join(fails)}")

if passing:
    print(f"Recommendation: {min(passing)[1]}, about Rs {min(passing)[0]:,.2f} a month")
else:
    print("No model meets every rule. Try a better prompt or routing.")
