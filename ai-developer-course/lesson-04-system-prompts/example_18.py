# AI Developer Lesson 4: System Prompts and Roles
# Section: 13. Debugging walkthrough
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/system-prompts-and-roles-make-ai-model.html

TEMPLATE = """Sort the ticket into one label.
Reply as JSON like {"label": "network"}.
Ticket: {ticket}"""

prompt = TEMPLATE.format(ticket="VPN drops every hour")
print(prompt)
