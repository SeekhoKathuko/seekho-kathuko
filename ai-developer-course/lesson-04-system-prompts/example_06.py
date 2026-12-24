# AI Developer Lesson 4: System Prompts and Roles
# Section: Real-time scenario 1: IT helpdesk triage that kept guessing
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/system-prompts-and-roles-make-ai-model.html

import re

def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower()))

def fake_classifier(examples, ticket):
    """Pretend model: copies the label of the most similar example."""
    best, best_score = "not sure", 0
    for text, label in examples:
        score = len(words(ticket) & words(text))
        if score > best_score:
            best, best_score = label, score
    return best

def clean_label(reply):
    word = reply.strip().strip(".").lower()
    return word if word in {"hardware", "account", "network", "software", "other"} else "other"

SHOTS = [("laptop screen is cracked", "hardware"),
         ("password expired cannot log in", "account"),
         ("wifi keeps dropping on 2nd floor", "network"),
         ("account locked after 3 tries", "account"),   # added after review
         ("printer jams paper", "hardware")]            # added after review
TICKETS = [("laptop keyboard not working", "hardware"),
           ("cannot log in after password reset", "account"),
           ("my account is locked", "account"),
           ("printer on 3rd floor jams paper", "hardware"),
           ("need the canteen menu", "other")]

for n in (0, 3, 5):
    wrong = []
    for text, truth in TICKETS:
        got = clean_label(fake_classifier(SHOTS[:n], text))
        if got != truth:
            wrong.append(f"{text} -> {got}")
    print(f"{n} examples: {len(TICKETS) - len(wrong)}/{len(TICKETS)} correct")
    if 0 < len(wrong) <= 2:
        print("   wrong:", wrong)
