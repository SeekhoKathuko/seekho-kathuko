# AI Developer Lesson 4: System Prompts and Roles
# Section: Exercise 8
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/system-prompts-and-roles-make-ai-model.html

import re
from pathlib import Path

changelog = Path("prompts/CHANGELOG.txt").read_text()
missing = []
for path in sorted(Path("prompts").glob("*_v*.txt")):
    name, version = path.stem.split("_v")
    if not re.search(rf"^{name} v{version} \(", changelog, re.MULTILINE):
        missing.append(path.name)
print("Missing from CHANGELOG:", missing or "none")
