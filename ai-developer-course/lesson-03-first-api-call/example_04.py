# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Example 3: Check a .env file without changing anything
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

from pathlib import Path
from dotenv import dotenv_values

Path("practice.env").write_text(
    '# practice settings\nAI_API_KEY=sk-practice-1234\nAI_MODEL="MODEL_NAME"\nAI_TIMEOUT=30\n')
settings = dotenv_values("practice.env")
print({name: value[:3] + "..." if "KEY" in name else value
       for name, value in settings.items()})
print(int(settings["AI_TIMEOUT"]) * 2)
Path("practice.env").unlink()
