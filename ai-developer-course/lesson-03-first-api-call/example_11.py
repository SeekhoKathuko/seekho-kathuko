# AI Developer Lesson 3: Your First AI API Call in Python
# Section: Example 9: A logger that hides keys automatically
# Full explanation: https://seekhokathuko.blogspot.com/2026/12/your-first-ai-api-call-in-python-keep.html

import os
import re
import sys
import logging

class HideSecrets(logging.Filter):
    def __init__(self, secrets):
        super().__init__()
        self.secrets = [s for s in secrets if s]
    def filter(self, record):
        text = record.getMessage()
        for secret in self.secrets:
            text = text.replace(secret, "[HIDDEN]")
        record.msg, record.args = re.sub(r"Bearer [^\s'\"]+", "Bearer [HIDDEN]", text), ()
        return True

logging.basicConfig(stream=sys.stdout, level=logging.INFO, force=True,
                    format="%(levelname)s %(name)s: %(message)s")
log = logging.getLogger("ops")
log.addFilter(HideSecrets([os.environ["AI_API_KEY"]]))

log.info("request id=%s model=%s tokens=%d", "req-0042", "MODEL_NAME", 180)
log.warning("careless line: %s", {"Authorization": "Bearer " + os.environ["AI_API_KEY"]})
log.error("key typed by mistake: %s", os.environ["AI_API_KEY"])
log.debug("hidden: level is INFO")
