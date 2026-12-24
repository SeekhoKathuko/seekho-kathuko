# AI Developer Lesson 1: What Is an LLM?
# Section: Real-time scenario 2: IT support ticket summariser hits the context limit
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/ai-developer-lesson-1-what-llm-is.html

def rough_tokens(text):
    return max(1, round(len(text) / 4)) if text else 0

def clean_email(body):
    kept = []
    for line in body.splitlines():
        low = line.strip().lower()
        if low.startswith(">"):                        # quoted old text
            continue
        if low.startswith(("regards", "disclaimer:")): # signature and footer
            break
        if low:
            kept.append(line.strip())
    return " ".join(kept)

def fit_thread(emails, budget):
    cleaned = [clean_email(e) for e in emails]
    used, newest = rough_tokens(cleaned[0]), []       # always keep the first email
    for text in reversed(cleaned[1:]):
        if used + rough_tokens(text) > budget:
            break
        newest.insert(0, text)
        used += rough_tokens(text)
    skipped = len(cleaned) - 1 - len(newest)
    note = [f"[{skipped} middle emails left out]"] if skipped else []
    return [cleaned[0]] + note + newest, used

footer = "\nRegards,\nIT Service Desk\nDisclaimer: confidential, for the named recipient only. " * 3
thread = [
    "Hi team,\nMy mail app (laptop PN-4471) crashes when I open any PDF." + footer,
    "Please open the mail app in safe mode and tell us what happens." + footer,
    "Safe mode works. Normal mode still crashes.\n> Please open the mail app in safe mode." + footer,
    "We disabled the PDF preview add-in. Please restart." + footer,
    "Still crashes, but only for PDFs from the vendor portal." + footer,
    "Raised with the desktop team as INC-20931." + footer,
]
print("Raw thread: about", sum(rough_tokens(e) for e in thread), "tokens")
kept, used = fit_thread(thread, budget=50)
print("Sent: about", used, "tokens")
for part in kept:
    print(" -", part)
