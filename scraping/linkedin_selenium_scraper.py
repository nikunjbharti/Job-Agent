from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time
import random

class LinkedInBrowserScraper:
    def __init__(self, headless=False):
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless")
        options.add_argument("--start-maximized")
        options.add_argument("--disable-blink-features=AutomationControlled")
        
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    def login(self, username, password):
        self.driver.get("https://www.linkedin.com/login")
        time.sleep(random.uniform(2,4))
        
        self.driver.find_element(By.ID, "username").send_keys(username)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.XPATH, '//button[@type="submit"]').click()
        time.sleep(random.uniform(3,5))
        print("Logged in successfully")

    def fetch_jobs(self, search_query="Data Scientist India", pages=1):
        jobs = []
        base_url = f"https://www.linkedin.com/jobs/search/?keywords={search_query.replace(' ','%20')}"
        self.driver.get(base_url)
        time.sleep(random.uniform(3,6))

        for page in range(pages):
            soup = BeautifulSoup(self.driver.page_source, "html.parser")
            job_cards = soup.select("ul.jobs-search__results-list li")
            
            for card in job_cards:
                title_tag = card.select_one("h3")
                company_tag = card.select_one("h4")
                location_tag = card.select_one(".job-search-card__location")
                link_tag = card.select_one("a")
                
                if title_tag and company_tag and location_tag and link_tag:
                    job = {
                        "Title": title_tag.get_text(strip=True),
                        "Company": company_tag.get_text(strip=True),
                        "Location": location_tag.get_text(strip=True),
                        "Apply_URL": link_tag['href']
                    }
                    jobs.append(job)
            
            # Click next page button
            try:
                next_button = self.driver.find_element(By.XPATH, '//button[@aria-label="Next"]')
                next_button.click()
                time.sleep(random.uniform(4,7))
            except:
                break
        return jobs

    def close(self):
        self.driver.quit()
