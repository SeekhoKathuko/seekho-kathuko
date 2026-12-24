# AI Developer Lesson 4: System Prompts and Roles
# Section: Example 7: Parse a JSON reply safely
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/system-prompts-and-roles-make-ai-model.html

import json

def parse_reply(reply):
    """Return a dict, or None if the reply is not the JSON we asked for."""
    text = reply.strip()
    if text.startswith("```"):          # some models wrap JSON in a code fence
        text = text.strip("`").removeprefix("json").strip()
    try:
        data = json.loads(text)
    except json.JSONDecodeError as err:
        print("  Not JSON:", err)
        return None
    if not isinstance(data, dict) or "label" not in data:
        print("  No 'label' key")
        return None
    return data

for s in ['{"label": "network", "urgent": true}',
          '```json\n{"label": "account"}\n```',
          'The label is network.',
          '["network"]']:
    print(parse_reply(s))
