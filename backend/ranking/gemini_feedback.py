# backend/ranking/gemini_feedback.py
import os
from dotenv import load_dotenv
from typing import List, Dict, Any
from google import genai

from store import STORE

load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")
DEFAULT_MODEL = os.getenv("GEMINI_MODEL", "models/gemini-2.0-flash")


# ---------- Collect Experience & Project elements ----------
def _collect_items() -> List[Dict[str, Any]]:
    items = []
    resume = STORE.resume
    for section_key, section in resume.sections.items():
        sec_name = section.name.lower() if hasattr(section, "name") else ""
        for el_id, element in section.elements.items():
            if getattr(element, "type", "").lower() in ("project", "experience") or sec_name in ("projects", "experience"):
                items.append({
                    "id": element.id,
                    "type": element.type,
                    "title": getattr(element, "title", ""),
                    "organization": getattr(element, "organization", None),
                    "descriptions": getattr(element, "descriptions", []),
                    "section_key": section_key,
                    "element": element  # keep pointer to object
                })
    return items


# ---------- Build per-item feedback prompt ----------
def _build_feedback_prompt(item: Dict[str, Any]) -> str:
    desc = "\n".join(item.get("descriptions", []))
    return f"""
You are an expert resume reviewer.
Evaluate the following {item['type']} entry for structure, clarity, and use of the STAR (Situation–Task–Action–Result) framework.

Title: {item['title']}
Organization: {item.get('organization', '')}
Descriptions:
{desc}

Provide a short, 2–3 sentence critique:
- Mention which STAR parts are strong or missing.
- Suggest 1 clear improvement.
Keep tone concise and professional.
"""


# ---------- Call Gemini ----------
def _call_gemini(prompt: str) -> str:
    if not API_KEY:
        return "Feedback unavailable (missing API key)."

    client = genai.Client(api_key=API_KEY)
    resp = client.models.generate_content(
        model=DEFAULT_MODEL,
        contents=prompt
    )

    # Extract plain text robustly
    text = getattr(resp, "text", None) or getattr(resp, "output_text", None)
    if not text and hasattr(resp, "candidates"):
        for c in resp.candidates:
            part = getattr(c, "content", None)
            if not part:
                continue
            parts = getattr(part, "parts", None)
            if parts and len(parts) > 0:
                maybe = getattr(parts[0], "text", None) or parts[0].get("text", "")
                if maybe:
                    text = maybe
                    break
    return text or "(No feedback returned.)"


# ---------- Overall summary ----------
def _build_summary_prompt(all_feedback: List[str]) -> str:
    joined = "\n\n".join(all_feedback)
    return f"""
You are an expert resume coach.
Given the feedback for each entry below, write a 3–4 sentence overall summary of the resume’s strengths and weaknesses regarding the STAR framework.

Feedbacks:
{joined}
"""


# ---------- Public entry point ----------
def generate_feedback() -> str:
    """
    1. Collect resume items
    2. Generate per-element feedback via Gemini
    3. Generate overall summary feedback
    4. Update STORE with new feedback fields
    5. Return overall feedback string
    """
    items = _collect_items()
    all_feedback_texts = []

    for item in items:
        prompt = _build_feedback_prompt(item)
        feedback = _call_gemini(prompt)
        item["element"].feedback = feedback
        all_feedback_texts.append(f"{item['title']}: {feedback}")

    return all_feedback_texts