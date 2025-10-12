# backend/store.py
from typing import Dict
import uuid
from fastapi import HTTPException
from backend.models import Resume, Section, Element, InfoElement

class InMemoryStore:
    """
    Manages the single, active Resume object in memory.
    Since this is a simple, single-instance FastAPI app, we rely on
    Python's GIL and atomic dictionary operations for thread safety.
    """
    def __init__(self):
        # The single instance of the resume data
        self.resume: Resume = self._initialize_resume()

    def _initialize_resume(self) -> Resume:
        """Helper to create a fresh Resume object with default sections."""
        default_sections = {
            str(uuid.uuid4()): Section(name="Education", inUse=True, elements={}),
            str(uuid.uuid4()): Section(name="Work Experience", inUse=True, elements={}),
            str(uuid.uuid4()): Section(name="Projects", inUse=True, elements={}),
            str(uuid.uuid4()): Section(name="Skills", inUse=True, elements={})
        }
        return Resume(sections=default_sections, personal_details=InfoElement())
    
# -------------------------------------------------------------
# 1. RESUME OPERATIONS
# -------------------------------------------------------------

    def create_resume(self) -> Resume:
        """Initializes/clears the resume store."""
        self.resume = self._initialize_resume()
        return self.resume

# -------------------------------------------------------------
# 2. PERSONAL DETAILS OPERATIONS
# -------------------------------------------------------------

    def update_personal_details(self, info: InfoElement) -> InfoElement:
        """Replaces the entire InfoElement struct."""
        self.resume.personal_details = info
        return self.resume.personal_details

# -------------------------------------------------------------
# 3. SECTION OPERATIONS
# -------------------------------------------------------------

    def add_section(self, new_section: Section) -> Section:
        """Adds a section, generating the UUID."""
        new_section.id = str(uuid.uuid4())

        self.resume.sections[new_section.id] = new_section
        return new_section

    def update_section_metadata(self, id: str, section_data: Section) -> None:
        """Updates the Name and InUse fields of an existing section."""
        if id not in self.resume.sections:
            raise HTTPException(status_code=404, detail="Section not found")
        
        existing_section = self.resume.sections[id]
        existing_section.name = section_data.name
        existing_section.inUse = section_data.inUse

    def delete_section(self, id: str) -> None:
        """Removes a section from the resume by ID."""
        if id not in self.resume.sections:
            raise HTTPException(status_code=404, detail="Section not found")
        
        del self.resume.sections[id]

# -------------------------------------------------------------
# 4. ELEMENT OPERATIONS
# -------------------------------------------------------------

    def add_element(self, section_id: str, new_element: Element) -> Element:
        """Adds an element, generating the UUID."""
        if section_id not in self.resume.sections:
            raise HTTPException(status_code=404, detail="Section not found")
            
        new_element.id = str(uuid.uuid4())
        
        self.resume.sections[section_id].elements[new_element.id] = new_element
        return new_element

    def update_element(self, section_id: str, element_id: str, updated_element: Element) -> Element:
        """Updates an existing element (full replacement)."""
        if section_id not in self.resume.sections:
            raise HTTPException(status_code=404, detail="Section not found")
        
        section = self.resume.sections[section_id]
        if element_id not in section.elements:
            raise HTTPException(status_code=404, detail="Element not found")

        updated_element.id = element_id 
        
        section.elements[element_id] = updated_element
        return updated_element

    def delete_element(self, section_id: str, element_id: str) -> None:
        """Removes an element from the specified section by ID."""
        if section_id not in self.resume.sections:
            raise HTTPException(status_code=404, detail="Section not found")
        
        section = self.resume.sections[section_id]
        if element_id not in section.elements:
            raise HTTPException(status_code=404, detail="Element not found")

        del section.elements[element_id]
        
# Create the singleton store instance
STORE = InMemoryStore()