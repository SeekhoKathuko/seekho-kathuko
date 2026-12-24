# AI Developer Lesson 4: System Prompts and Roles
# Section: Example 4: Check replies against three rules
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/system-prompts-and-roles-make-ai-model.html

import re

def check_reply(reply):
    """Return a list of broken rules. An empty list means the reply passed."""
    problems = []
    low = reply.lower()
    if len([s for s in re.split(r"[.!?]+", reply) if s.strip()]) > 3:
        problems.append("over 3 sentences")
    if re.search(r"\b(we will|i will) refund\b", low):
        problems.append("promised refund")
    if re.search(r"\b(share|send|tell)\b.{0,20}\b(otp|password|pin)\b", low):
        problems.append("asked for secret")
    return problems

for r in ["Sorry about the jar. Our team will confirm by tomorrow.",
          "Sure! We will refund Rs 1,250.00 today.",
          "Please share the OTP to verify you.",
          "Hi. Thanks. It left. It is in Pune. It reaches soon.",
          "We will never ask for your OTP."]:
    print(check_reply(r) or "PASS", "|", r)
