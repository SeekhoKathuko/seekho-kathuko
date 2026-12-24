# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Mini project: ticket triage for an IT helpdesk, Pune
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

import csv
import io
import fake_ai
from ai_client import ask_ai, AIError, usage_total

LABELS = {"Access", "Billing", "Hardware", "Network", "Other"}
tickets = [("T-101", "Forgot my VPN password"), ("T-102", "Refund not received"),
           ("T-103", "Printer on floor 3 jams"), ("T-104", "Wi-Fi slow in Pune office")]
fake_ai.plan("Access", 429, "Billing", "hardware", "Network issue")

rows, failed = [], []
for ticket_id, text in tickets:
    try:
        label = ask_ai(f"Classify as one of {sorted(LABELS)}: {text}",
                       max_tokens=5, temperature=0, sleep=lambda s: None).title()
    except AIError as err:
        failed.append(ticket_id)
        continue
    rows.append((ticket_id, label if label in LABELS else "Other", text))

out = io.StringIO()
writer = csv.writer(out)
writer.writerow(["ticket", "label", "text"])
writer.writerows(rows)
print(out.getvalue().strip())
print(f"classified {len(rows)}, failed {len(failed)}, tokens {usage_total['input_tokens'] + usage_total['output_tokens']}")
