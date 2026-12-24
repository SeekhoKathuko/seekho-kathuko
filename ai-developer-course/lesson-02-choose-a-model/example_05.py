# AI Developer Lesson 2: How to Choose an AI Model
# Section: Example 5: Median and 90th percentile
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

import statistics

# Example timings for practice: seconds to first token, measured 10 times
small_ttft = [0.31, 0.28, 0.35, 0.30, 0.29, 0.33, 0.95, 0.32, 0.30, 0.31]
large_ttft = [1.20, 1.45, 1.10, 1.38, 1.25, 1.30, 2.90, 1.22, 1.35, 1.28]

def summary(name, times):
    ordered = sorted(times)
    p90 = ordered[int(0.9 * len(ordered)) - 1]   # 9th of 10 values
    print(f"{name}: average {statistics.mean(times):.2f} s, "
          f"median {statistics.median(times):.2f} s, "
          f"90th percentile {p90:.2f} s, worst {max(times):.2f} s")

summary("small-model", small_ttft)
summary("large-model", large_ttft)
