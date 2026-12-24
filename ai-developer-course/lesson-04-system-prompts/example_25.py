# AI Developer Lesson 4: System Prompts and Roles
# Section: Exercise 6
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/system-prompts-and-roles-make-ai-model.html

def script_of(text):
    counts = {"Devanagari": 0, "Tamil": 0, "Latin": 0}
    for ch in text:
        if "\u0900" <= ch <= "\u097F":
            counts["Devanagari"] += 1
        elif "\u0B80" <= ch <= "\u0BFF":
            counts["Tamil"] += 1
        elif ch.isascii() and ch.isalpha():
            counts["Latin"] += 1
    return max(counts, key=counts.get)

for user, reply in [("मेरा ऑर्डर कहाँ है?", "आपका ऑर्डर कल आएगा।"),
                    ("என் ஆர்டர் எங்கே?", "Your order arrives tomorrow.")]:
    print("PASS" if script_of(user) == script_of(reply) else "FAIL", script_of(user), "->", script_of(reply))
