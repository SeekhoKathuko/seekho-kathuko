# AI Developer Lesson 2: How to Choose an AI Model
# Section: Solution 3: Accuracy with mistakes
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

def evaluate(predictions, dataset):
    wrong = [(n, text, exp, pred)
             for n, (pred, (text, exp)) in enumerate(zip(predictions, dataset), start=1)
             if pred.strip().lower() != exp]
    return 1 - len(wrong) / len(dataset), wrong

dataset = [("Salary not credited", "payroll"), ("Apply 2 days leave", "leave"),
           ("Form 16 not received", "tax"), ("Leave balance zero", "leave")]
acc, wrong = evaluate(["payroll", "Leave", "payroll", "leave"], dataset)
print(f"Accuracy: {acc:.0%}")
for item in wrong:
    print("Wrong:", item)
