# AI Developer Lesson 4: System Prompts and Roles
# Section: Exercise 2
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/system-prompts-and-roles-make-ai-model.html

def within_word_limit(reply, limit=40):
    count = len(reply.split())
    return count <= limit, count

for reply in ["Your parcel reaches Madurai 625001 tomorrow.", "word " * 45]:
    ok, count = within_word_limit(reply)
    print("PASS" if ok else "FAIL", count, "words")
