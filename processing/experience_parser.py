import re

def is_experience_valid(job_text, max_years=4):
    job_text = job_text.lower()

    # Common patterns
    patterns = [
        r"(\d+)\s*-\s*(\d+)\s*years",
        r"(\d+)\+\s*years",
        r"minimum\s*(\d+)\s*years"
    ]

    for p in patterns:
        match = re.search(p, job_text)
        if match:
            years = int(match.groups()[0])
            return years <= max_years

    # Fresher / Junior keywords
    fresher_keywords = ["fresher", "entry level", "junior", "0-2", "1-3"]
    return any(k in job_text for k in fresher_keywords)
