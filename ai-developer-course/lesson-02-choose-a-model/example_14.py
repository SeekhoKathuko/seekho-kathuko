# AI Developer Lesson 2: How to Choose an AI Model
# Section: Real-time scenario 2: Contract summariser, Chennai (quality first)
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-2-how-to-choose-ai.html

CONTRACTS, IN_TOK, OUT_TOK = 120, 22_000, 900
IN_PRICE, OUT_PRICE = 400, 1600            # large model, example prices
per = (IN_TOK * IN_PRICE + OUT_TOK * OUT_PRICE) / 1_000_000
print(f"Rs {per:.2f} per contract, Rs {per * CONTRACTS:,.2f} a month")

MUST_HAVE = ["termination", "payment terms", "penalty", "jurisdiction", "renewal"]
summaries = {
    "mid-model": "Payment terms 45 days. Penalty 2% weekly. "
                 "Jurisdiction Chennai. Renewal yearly.",
    "large-model": "Termination on 60 days notice. Payment terms 45 days. "
                   "Penalty 2% weekly. Jurisdiction Chennai. Renewal each April.",
}
for model, text in summaries.items():
    missing = [c for c in MUST_HAVE if c not in text.lower()]
    print(f"{model}: missing {missing or 'nothing'}")
