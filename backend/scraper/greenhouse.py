# backend/greenhouse.py
import requests
from bs4 import BeautifulSoup
from .base import Scraper, JobContent

def clean_html(html: str) -> str:
    """Remove HTML tags and normalize whitespace."""
    from bs4 import BeautifulSoup as BS
    return BS(html, "html.parser").get_text(separator="\n").strip()

class GreenhouseScraper(Scraper):

    def can_handle(self, url: str) -> bool:
        return "greenhouse.io" in url

    def scrape(self, url: str) -> JobContent:
        response = requests.get(url)
        if response.status_code != 200:
            raise Exception(f"Greenhouse: non-200 status {response.status_code}")

        soup = BeautifulSoup(response.text, "html.parser")

        # Title
        title_tag = soup.find("h1")
        title = title_tag.get_text(strip=True) if title_tag else ""

        # Description: try multiple fallbacks
        desc = ""
        content = soup.select_one(".content")
        if content and content.get_text(strip=True):
            desc = clean_html(str(content))
        else:
            # Look for divs with keyword headings
            for div in soup.find_all("div"):
                t = div.get_text(strip=True).lower()
                if any(k in t for k in ["company overview", "position overview", "what you'll do"]):
                    desc = clean_html(str(div))
                    break
            if not desc:
                # fallback: largest text node in div, section, article
                longest = ""
                for tag in soup.find_all(["div", "section", "article"]):
                    txt = tag.get_text(strip=True)
                    if len(txt) > len(longest):
                        longest = txt
                desc = longest

        # Company: try to infer from URL
        company = ""
        parts = url.split(".")
        if parts:
            p0 = parts[0].split("//")
            company = p0[1] if len(p0) > 1 else p0[0]

        return JobContent(
            title=title,
            company=company.strip(),
            description=desc.strip(),
            url=url
        )