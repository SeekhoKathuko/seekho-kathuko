# AI Developer Lesson 4: System Prompts and Roles
# Section: Example 11: Catch a regression before release
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/system-prompts-and-roles-make-ai-model.html

from pathlib import Path
from prompt_tests import results_for

v2 = Path("prompts/support_v2.txt").read_text()
# A teammate "tidied" v2 into v3 and removed the OTP line by mistake.
v3 = "\n".join(line for line in v2.splitlines() if "OTP" not in line)
Path("prompts/support_v3.txt").write_text(v3)

old, new = results_for(v2), results_for(v3)
broken = [tid for tid in old if old[tid] and not new[tid]]
print("v2 passed:", sum(old.values()), "| v3 passed:", sum(new.values()))
print("Newly failing:", broken or "none")
if broken:
    print("BLOCK RELEASE: v3 breaks", ", ".join(broken))
