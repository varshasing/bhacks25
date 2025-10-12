# backend/gemini.py
from backend.canned_resume import populate_canned_resume
from backend.scraper.scraper import get_job_description_from_url  # we'll define this helper next
from backend.ranking.gemini_ranker import rank_and_update_store
from backend.store import STORE
import sys

def run(url: str):
    # 1) populate canned resume
    populate_canned_resume()

    # 2) scrape the url (returns cleaned job description text)
    job_desc = get_job_description_from_url(url)
    if not job_desc:
        print("Failed to scrape job description.")
        return
    
    #print("Job Description Snippet:", job_desc[:500], "...\n")

    # 3) run the ranking + update in memory
    selected = rank_and_update_store(job_desc, top_n=2)

    print("Selected top IDs:", selected)
    print("Updated resume (showing in_use flags):")
    print(STORE.resume.model_dump_json(indent=2))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python -m backend.gemini <job_url>")
    else:
        run(sys.argv[1])