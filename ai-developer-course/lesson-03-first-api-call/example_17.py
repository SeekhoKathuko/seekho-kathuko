# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Real-time scenario 2: A key pushed to a public repository: the next 10 minutes
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

import re

SECRET = re.compile(r"(key|secret|token)\w*\s*=\s*['\"][A-Za-z0-9_\-]{12,}['\"]", re.I)
files = {"report.py": 'API_KEY = "sk-live-9f8e7d6c5b4a3210"',
         "config.py": 'API_KEY = os.environ["AI_API_KEY"]'}
for name, text in files.items():
    for number, line in enumerate(text.splitlines(), 1):
        if SECRET.search(line):
            print(f"{name}:{number}: possible secret, do not commit")
print("scan finished")
