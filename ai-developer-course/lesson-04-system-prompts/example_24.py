# AI Developer Lesson 4: System Prompts and Roles
# Section: Exercise 5
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/system-prompts-and-roles-make-ai-model.html

names = ["support_v1.txt", "support_v2.txt", "support_v9.txt", "support_v10.txt"]

print("Text sort picks :", max(names))
print("Number sort picks:", max(names, key=lambda n: int(n.split("_v")[1].removesuffix(".txt"))))
