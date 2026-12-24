# AI Developer Lesson 2: How to Choose an AI Model
# Section: Real-time scenario 1: IT helpdesk ticket classifier, Pune (cost first)
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

TICKETS_PER_DAY, DAYS = 6000, 26
IN_TOK, OUT_TOK = 380, 5          # instructions + ticket; one-word label

models = {  # name: (input Rs/M, output Rs/M, correct out of 50)
    "small-model": (10, 40, 47),
    "mid-model":   (80, 320, 48),
}
for name, (ip, op, correct) in models.items():
    acc = correct / 50
    month = (IN_TOK * ip + OUT_TOK * op) / 1_000_000 * TICKETS_PER_DAY * DAYS
    wrong = round(TICKETS_PER_DAY * (1 - acc))
    print(f"{name}: {acc:.0%} correct, about {wrong} wrong a day, Rs {month:,.2f} a month")
