import re

def is_recent_job(text, max_days=14):
    text = text.lower()

    match = re.search(r"(\d+)\s+day", text)
    if match:
        return int(match.group(1)) <= max_days

    if "today" in text or "just posted" in text or "1 day ago" in text:
        return True

    return False
