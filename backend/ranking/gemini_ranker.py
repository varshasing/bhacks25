# backend/ranking/gemini_ranker.py
import os
import json
from dotenv import load_dotenv
from typing import List, Dict, Any

from google import genai

from backend.store import STORE
from backend.models import ProjectElement, ExperienceElement, Element

load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")  # set this in .env

# Choose a fast model available in your account (you printed available models earlier)
DEFAULT_MODEL = os.getenv("GEMINI_MODEL", "models/gemini-2.0-flash")

# ---------- helpers to extract items from STORE ----------
def _collect_items() -> List[Dict[str, Any]]:
    """Return list of dicts for Projects & Experiences from STORE."""
    items = []
    resume = STORE.resume
    for section_key, section in resume.sections.items():
        sec_name = section.name.lower() if hasattr(section, "name") else ""
        # accept any section that contains projects or experience by type or name
        for el_id, element in section.elements.items():
            if getattr(element, "type", "").lower() in ("project", "experience") or sec_name in ("projects", "experience", "experience"):
                items.append({
                    "id": element.id,
                    "type": element.type,
                    "title": getattr(element, "title", ""),
                    "organization": getattr(element, "organization", None),
                    "descriptions": getattr(element, "descriptions", []),
                    "section_key": section_key
                })
    print("check the items: ", items)
    return items

# ---------- build prompt ----------
def _build_prompt(job_desc: str, items: List[Dict[str, Any]], top_n: int) -> str:
    """
    Build a deterministic prompt that asks the model to rank *all* items
    by relevance and return a JSON array of their IDs in order.
    Always return exactly 'top_n' or all if fewer exist.
    """
    lines = [
        "You are an expert resume evaluator.",
        "Given the job description and the candidate's experiences/projects below,",
        f"rank ALL entries by their relevance to the job description.",
        f"Return a JSON array (list) of their IDs (strings), sorted from most to least relevant.",
        f"Always include exactly {top_n} IDs. If fewer entries exist, include all of them.",
        "Respond ONLY with that JSON array — no text, comments, or explanations.",
        "",
        "Job Description:",
        job_desc,
        "",
        "Entries:"
    ]

    for it in items:
        desc = " ".join(it["descriptions"]) if it["descriptions"] else ""
        entry_block = (
            f"ID: {it['id']}\n"
            f"Type: {it['type']}\n"
            f"Title: {it['title']}\n"
            f"Organization: {it.get('organization','')}\n"
            f"Descriptions: {desc}\n"
        )
        lines.append(entry_block)

    # enforce deterministic example
    lines.append(
        "\nReturn only the JSON array, for example:\n"
        "[\"25a127b3-e5a4-4968-9db2-733712fd67e5\", \"c509cbd0-9752-486c-978e-1a26a7a3a0dc\"]"
    )

    return "\n".join(lines)

# ---------- call Gemini (or fallback) ----------
def _call_gemini_for_ranking(prompt: str, top_n: int) -> List[str]:
    """
    Calls Google genai client to generate the JSON list.
    Handles Gemini 1.x and 2.x response formats safely.
    """
    if not API_KEY:
        # fallback simple heuristic: return first up to top_n ids
        ids = []
        for line in prompt.splitlines():
            if line.startswith("ID: "):
                ids.append(line[len("ID: "):].strip())
        return ids[:top_n]

    client = genai.Client(api_key=API_KEY)
    resp = client.models.generate_content(
        model=DEFAULT_MODEL,
        contents=prompt
    )

    # Try to extract text robustly
    text = None
    try:
        if hasattr(resp, "text") and resp.text:
            text = resp.text
        elif hasattr(resp, "output_text") and resp.output_text:
            text = resp.output_text
        elif hasattr(resp, "candidates") and resp.candidates:
            # Gemini 2.0 sometimes returns structured candidates
            for c in resp.candidates:
                try:
                    part = c.get("content") or getattr(c, "content", None)
                    if not part:
                        continue
                    # parts might be a list of dicts with "text"
                    parts = part.get("parts") if isinstance(part, dict) else getattr(part, "parts", None)
                    if parts and len(parts) > 0:
                        maybe_text = parts[0].get("text") if isinstance(parts[0], dict) else getattr(parts[0], "text", "")
                        if maybe_text:
                            text = maybe_text
                            break
                except Exception:
                    continue
        if not text:
            raise ValueError("Gemini API returned empty text.")
    except Exception as e:
        print("⚠️ Could not extract model text from response:", e)
        print("Full raw response object:", resp)
        return []

    # Debug log
    print("🪶 Gemini raw text output:\n", text)

    # Try to parse JSON
    try:
        parsed = json.loads(text)
        if not isinstance(parsed, list):
            raise ValueError("Gemini did not return a JSON list.")
        return parsed
    except json.JSONDecodeError:
        print("⚠️ Gemini output not valid JSON. Output was:\n", text)
        # fallback: try to extract IDs manually
        ids = []
        for token in text.replace("\n", " ").replace("[", " ").replace("]", " ").replace('"', " ").split():
            if "-" in token and len(token) > 8:  # crude UUID-like detection
                ids.append(token.strip(", "))
        return ids[:top_n]

# ---------- public function ----------
def rank_and_update_store(job_description: str, top_n: int = 3) -> List[str]:
    """
    1) Collect projects & experiences from STORE
    2) Ask Gemini to pick top_n IDs
    3) Update STORE.resume elements' in_use flags (True for top_n, False otherwise)
    4) Update section-level in_use flags
    5) Return the list of selected IDs
    """
    items = _collect_items()
    prompt = _build_prompt(job_description, items, top_n)
    selected_ids = _call_gemini_for_ranking(prompt, top_n)

    # Only keep up to top_n (model might return more/less)
    selected_ids = selected_ids[:top_n]

    # Update STORE element-level in_use flags
    resume = STORE.resume
    for section_key, section in resume.sections.items():
        for el_id, element in section.elements.items():
            if getattr(element, "type", "").lower() in ("project", "experience"):
                if not hasattr(element, "in_use"):
                    element.in_use = False
                element.in_use = el_id in selected_ids

    # Update section-level in_use for only Experience/Project sections
    for section_key, section in resume.sections.items():
        # Check if this section contains any elements of type Experience or Project
        relevant_elements = [
            element
            for el_id, element in section.elements.items()
            if getattr(element, "type", "").lower() in ("project", "experience")
        ]
        if relevant_elements:
            # Set section in_use True if any relevant element is in_use
            section.in_use = any(getattr(el, "in_use", False) for el in relevant_elements)
        # else: leave section.in_use unchanged (e.g., Skills, Education)    

    return selected_ids
