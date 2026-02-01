import sys
import os

# Add parent directory to path so we can import our modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scraping.linkedin_selenium_scraper import LinkedInBrowserScraper
from config.skills import USER_SKILLS
from processing.skill_matcher import calculate_skill_match
from processing.experience_parser import is_experience_valid
from processing.date_parser import is_recent_job

LINKEDIN_EMAIL = "bhartinikunj2000@gmail.com"
LINKEDIN_PASSWORD = "Nikunj@123"

scraper = LinkedInBrowserScraper(headless=False)
scraper.login(LINKEDIN_EMAIL, LINKEDIN_PASSWORD)

jobs = scraper.fetch_jobs(
    search_query="Data Scientist India",
    pages=3
)

print(f"\nTotal jobs fetched: {len(jobs)}")

MATCHED_JOBS = []

for job in jobs:
    job_text = f"{job.get('Title','')} {job.get('Description','')}"

    # Filters
    recent = is_recent_job(job_text, max_days=14)
    exp_ok = is_experience_valid(job_text, max_years=4)
    score, matched_skills = calculate_skill_match(job_text, USER_SKILLS)

    if recent and exp_ok and score >= 20:  # 20% skill threshold
        job["Skill_Match_%"] = score
        job["Matched_Skills"] = matched_skills
        MATCHED_JOBS.append(job)

scraper.close()

print("\n✅ MATCHED JOBS\n")
for j in MATCHED_JOBS:
    print("-" * 60)
    print(j["Title"])
    print(j["Company"])
    print("Skill Match:", j["Skill_Match_%"], "%")
    print("Matched Skills:", j["Matched_Skills"])
    print(j["Apply_URL"])
