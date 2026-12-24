# AI Developer Lesson 1: What Is an LLM?
# Section: Real-time scenario 1: Cost estimate for 10,000 call notes
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

# ALL PRICES ARE EXAMPLE NUMBERS FOR PRACTICE
PRICE_IN, PRICE_OUT = 50.00, 200.00     # Rs per million tokens
NOTES = 10_000

def rough_tokens(text):
    return max(1, round(len(text) / 4)) if text else 0

samples = [
    "Customer from Hyderabad: debit card blocked after 3 wrong PINs. Verified identity, "
    "explained 24 hour unblock, raised SR-55120. Asked about annual fee waiver.",
    "Wants to change mobile number on savings account. Branch visit needed with ID. "
    "Unhappy, nearest branch is far. Offered video KYC slot.",
    "Asked for last five transactions. Sent by SMS after verification.",
]
avg_note = sum(rough_tokens(s) for s in samples) / len(samples)
print(f"Average note: about {avg_note:.0f} tokens")

for label, prompt_t, summary_t in [("Long prompt, long summary", 600, 250),
                                   ("Short prompt, 3 lines", 150, 80)]:
    t_in = NOTES * (prompt_t + avg_note)
    t_out = NOTES * summary_t
    rs = t_in / 1e6 * PRICE_IN + t_out / 1e6 * PRICE_OUT
    print(f"{label:26s} in {t_in:>10,.0f}  out {t_out:>9,.0f}  Rs {rs:,.2f}")
