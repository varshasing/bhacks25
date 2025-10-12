# backend/scorer.py
import json
from typing import List
from backend.scraper.scraper import JobContent

# Example Element structure
class ResumeElement:
    def __init__(self, element_type: str, title: str, descriptions: List[str], section_id: int = 0):
        self.type = element_type  # "project" or "experience"
        self.title = title
        self.descriptions = descriptions
        self.section_id = section_id

class ElementScore:
    def __init__(self, section_id: int, element_id: int, element_type: str, title: str, relevance: float):
        self.section_id = section_id
        self.element_id = element_id
        self.type = element_type
        self.title = title
        self.relevance = relevance

    def to_dict(self):
        return {
            "section_id": self.section_id,
            "element_id": self.element_id,
            "type": self.type,
            "title": self.title,
            "relevance": self.relevance
        }

# ----------------------
# Scoring Engine
# ----------------------
TOP_N = 2  # Top N elements to return

def score_elements(job: JobContent, elements: List[ResumeElement]) -> List[ElementScore]:
    scored_elements = []

    for idx, elem in enumerate(elements):
        try:
            relevance = call_gemini_for_score(job.description, elem)
            score = ElementScore(
                section_id=elem.section_id,
                element_id=idx,
                element_type=elem.type,
                title=elem.title,
                relevance=relevance
            )
            scored_elements.append(score)
        except Exception as e:
            print(f"Error scoring element {elem.title}: {e}")
            continue

    # Sort descending by relevance
    scored_elements.sort(key=lambda x: x.relevance, reverse=True)
    return scored_elements[:TOP_N]

# ----------------------
# Gemini API Placeholder
# ----------------------
def call_gemini_for_score(job_desc: str, elem: ResumeElement) -> float:
    """
    Replace this with a real call to Gemini LLM.
    For now, it returns a dummy score between 0.0-1.0.
    """
    text = f"{elem.type}: {elem.title}\n" + "\n".join(f"- {d}" for d in elem.descriptions)
    prompt = f"""You are a career assistant.
Rate how relevant this resume element is to the job posting below.

Job Description:
{job_desc}

Resume Element:
{text}

Respond with JSON: {{ "relevance_score": <0.0-1.0> }}"""

    # TODO: Replace with actual API call
    # For testing, we generate a dummy relevance
    import random
    return round(random.uniform(0.0, 1.0), 2)