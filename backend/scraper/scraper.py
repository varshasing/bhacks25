# backend/scraper/scraper.py
from typing import Optional
from . import greenhouse, workday  # concrete implementations
from .base import Scraper, JobContent  # fixed import

# choose registered scrapers here
SCRAPERS = [
    greenhouse.GreenhouseScraper(),
    workday.WorkdayScraper(),
]

def get_job_description_from_url(url: str) -> Optional[str]:
    """
    Select scraper, scrape page, return cleaned job description string.
    """
    for s in SCRAPERS:
        try:
            if s.can_handle(url):
                job = s.scrape(url)  # should return JobContent model with .description
                print(f"Scraped job title: {job.title} at {job.company}")
                return job.description
        except Exception as e:
            print(f"Scraper error for {url}: {e}")
            return None
    print("No scraper can handle URL:", url)
    return None