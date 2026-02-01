def calculate_skill_match(job_text, user_skills):
    job_text = job_text.lower()
    matched = [s for s in user_skills if s in job_text]

    if not user_skills:
        return 0, []

    score = round(len(matched) / len(user_skills) * 100, 2)
    return score, matched

