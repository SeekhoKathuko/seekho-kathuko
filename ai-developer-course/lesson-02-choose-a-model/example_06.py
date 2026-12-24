# AI Developer Lesson 2: How to Choose an AI Model
# Section: Example 6: A tiny evaluation harness
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

# Test set: (ticket text, label a human expert chose)
eval_set = [
    ("VPN keeps disconnecting", "network"),
    ("Need access to finance folder", "access"),
    ("Excel crashes on GST report", "software"),
    ("Mouse not working", "hardware"),
    ("Account locked, reset password", "access"),
    ("Printer showing paper jam", "hardware"),
]
# Fake replies from two models (Lesson 3 gets real ones)
answers = {
    "small-model": ["network", "access", "software", "hardware", "access", "Software"],
    "large-model": ["network", "access", "software", "hardware", "access", "Hardware "],
}

def accuracy(predictions, dataset):
    right = 0
    for predicted, (text, expected) in zip(predictions, dataset):
        if predicted.strip().lower() == expected:
            right += 1
    return right / len(dataset)

for model, preds in answers.items():
    print(f"{model}: {accuracy(preds, eval_set):.1%} correct")
