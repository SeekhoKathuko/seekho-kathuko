# AI Developer Lesson 4: System Prompts and Roles
# Section: Example 9: A fake model for repeatable tests
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/system-prompts-and-roles-make-ai-model.html

from pathlib import Path
from fake_model import fake_model

for version in ("support_v1", "support_v2"):
    system = Path(f"prompts/{version}.txt").read_text()
    reply = fake_model([{"role": "system", "content": system},
                        {"role": "user", "content": "Jar broken. I want my money back."}])
    print(version, "->", reply)
