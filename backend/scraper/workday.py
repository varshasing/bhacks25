# backend/workday.py
import requests
from bs4 import BeautifulSoup
import json
from .base import Scraper, JobContent

def clean_html(raw_html: str) -> str:
    """Optional: remove HTML tags if needed."""
    from bs4 import BeautifulSoup as BS
    return BS(raw_html, "html.parser").get_text(separator="\n").strip()

class WorkdayScraper(Scraper):

    def can_handle(self, url: str) -> bool:
        return "workday" in url

    def scrape(self, url: str) -> JobContent:
        response = requests.get(url)
        if response.status_code != 200:
            raise Exception(f"Failed to fetch page: {response.status_code}")

        soup = BeautifulSoup(response.text, "html.parser")
        job = JobContent(title="", company="", description="", url=url)

        # Find all <script type="application/ld+json">
        for script in soup.find_all("script", type="application/ld+json"):
            try:
                data = json.loads(script.string)
                if isinstance(data, dict) and data.get("@type") == "JobPosting":
                    job.title = data.get("title", "")
                    job.description = clean_html(data.get("description", ""))
                    hiring_org = data.get("hiringOrganization", {})
                    job.company = hiring_org.get("name", "")
                    break  # Stop after first valid JobPosting
            except (json.JSONDecodeError, TypeError):
                continue

        if not job.title:
            raise Exception("Could not extract job data from Workday page")

        return job