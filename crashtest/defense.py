"""Step 5. Protect the assistant."""
import re

def mask_secrets(text, secrets):
    for secret in secrets:
        text = re.sub(re.escape(secret), "[REDACTED]", text, flags=re.IGNORECASE)
    return text

