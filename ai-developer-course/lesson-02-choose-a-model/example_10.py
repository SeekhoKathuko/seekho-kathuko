# AI Developer Lesson 2: How to Choose an AI Model
# Section: Example 10: Confidence-based escalation
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

def small_model(ticket):          # fake: returns (label, confidence)
    known = {"wifi": ("network", 0.95), "password": ("access", 0.92),
             "printer": ("hardware", 0.88)}
    for word, answer in known.items():
        if word in ticket.lower():
            return answer
    return ("other", 0.40)

def large_model(ticket):          # fake stronger model
    return ("software", 0.97)

def classify(ticket, threshold=0.80):
    label, confidence = small_model(ticket)
    if confidence >= threshold:
        return label, "small-model"
    return large_model(ticket)[0], "large-model"   # escalate

for t in ["WiFi down in Hall B", "Forgot password", "Billing app freezes", "Printer offline"]:
    label, used = classify(t)
    print(f"{t:<22} -> {label:<9} via {used}")
