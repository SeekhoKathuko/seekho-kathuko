# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Solution 6: Two-language prompt
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

def translate_prompt(text, target="English"):
    if not text.strip():
        raise ValueError("nothing to translate")
    return [{"role": "system", "content": f"Translate into {target}. Reply with the translation only."},
            {"role": "user", "content": text}]

print(translate_prompt("paise wapas kab milenge")[1])
