# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Real-time scenario 1: Night-shift incident summary for an operations team, Bengaluru
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

import random
import fake_ai
from ai_client import ask_ai, AIError

random.seed(1)
fake_ai.plan(503, "2 incidents. Pune payment gateway down 14 min, fixed by restart. "
                  "Chennai disk 91%, logs cleaned. Action: alert at 80%.")
notes = ["01:10 payment gateway errors, Pune", "01:24 gateway restarted, OK",
         "03:40 disk 91% on chn-db-2", "04:05 old logs removed, disk 62%"]
prompt = "Summarise for the manager in 2 lines:\n" + "\n".join(notes)
try:
    summary = ask_ai(prompt, max_tokens=120, temperature=0, sleep=lambda s: None)
except AIError as err:
    summary = f"AI summary unavailable ({err}). Raw notes:\n" + "\n".join(notes)
print(summary)
