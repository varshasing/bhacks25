from typing import List, Dict, Optional, Any, Union
from pydantic import BaseModel, Field, HttpUrl

class ElementBase(BaseModel):
    id: Optional[str] = None
    inUse: bool = True
    # Discriminator field used by Pydantic/FastAPI
    type: str = Field(..., title="Element Type") 

class EducationElement(ElementBase):
    type: str = "Education"
    school: str
    degree: str
    gpa: Optional[str] = None
    location: Optional[str] = None
    start_date: str
    end_date: str
    classes: Optional[str] = None

class ExperienceElement(ElementBase):
    type: str = "Experience"
    title: str
    organization: str
    location: Optional[str] = None
    start_date: str
    end_date: str
    descriptions: List[str] = []
    feedback: Optional[str] = None

class ProjectElement(ElementBase):
    type: str = "Project"
    title: str
    start_date: str
    end_date: str
    descriptions: List[str] = []
    link: Optional[str] = None
    feedback: Optional[str] = None

class ListElement(ElementBase):
    type: str = "List"
    categoryName: str
    items: str # Single string for comma-separated items

class LaTeXRequest(BaseModel):
    latex_code: str = Field(..., title="LaTeX Code", description="The LaTeX source code to compile")

Element = Union[
    EducationElement, 
    ExperienceElement, 
    ProjectElement, 
    ListElement
]

class Section(BaseModel):
    id: Optional[str] = None
    name: str
    inUse: bool = True
    elements: Dict[str, Element] = {}

class InfoElement(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    location: Optional[str] = None
    linkedin: Optional[str] = None
    website: Optional[str] = None
    link: Optional[str] = None

class GenerateResumeRequest(BaseModel):
    job_url: str
    
class Resume(BaseModel):
    sections: Dict[str, Section] = {}
    personal_details: InfoElement = InfoElement()