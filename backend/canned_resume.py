from backend.store import STORE
from backend.models import (
    InfoElement,
    Section,
    ExperienceElement,
    ProjectElement,
    ListElement,
)

def populate_canned_resume():
    """Populate the STORE with a canned resume for testing."""
    STORE.create_resume()  # reset everything

    # --- Personal Info ---
    info = InfoElement(
        name="Jane Doe",
        phone="(555) 555-1234",
        email="jane.doe@example.com",
        linkedin="linkedin.com/in/janedoe",
        website="janedoe.dev",
        link="github.com/janedoe"
    )
    STORE.update_personal_details(info)

    # --- Experience Section ---
    exp_section = Section(name="Experience", in_use=True)
    exp_section = STORE.add_section(exp_section)

    exp1 = ExperienceElement(
        type="Experience",
        title="Software Engineer Intern",
        organization="Innovatech",
        location="Boston, MA",
        start_date="May 2025",
        end_date="Aug 2025",
        descriptions=[
            "Optimized backend Go services to reduce latency by 15%.",
            "Developed REST APIs using the Gin framework."
        ]
    )

    exp2 = ExperienceElement(
        type="Experience",
        title="Research Assistant",
        organization="BU AI Lab",
        location="Boston, MA",
        start_date="Jan 2024",
        end_date="May 2024",
        descriptions=[
            "Developed NLP pipelines for resume classification.",
            "Implemented transformer-based ranking models."
        ]
    )

    STORE.add_element(exp_section.id, exp1)
    STORE.add_element(exp_section.id, exp2)

    # --- Projects Section ---
    proj_section = Section(name="Projects", in_use=True)
    proj_section = STORE.add_section(proj_section)

    proj1 = ProjectElement(
        type="Project",
        title="AI Resume Feedback Engine",
        start_date="Sept 2025",
        end_date="Oct 2025",
        descriptions=[
            "Developed a FastAPI backend to manage resume data.",
            "Integrated a local LLM to provide targeted feedback.",
        ],
        link="github.com/varshasing/bhacks25"
    )

    proj2 = ProjectElement(
        type="Project",
        title="Vision-LiDAR Fusion System",
        start_date="Feb 2025",
        end_date="Apr 2025",
        descriptions=[
            "Fused 2D LiDAR and camera data for robot navigation.",
            "Implemented real-time obstacle detection and mapping."
        ]
    )

    STORE.add_element(proj_section.id, proj1)
    STORE.add_element(proj_section.id, proj2)

    # --- Skills Section ---
    skills_section = Section(name="Skills", in_use=True)
    skills_section = STORE.add_section(skills_section)

    skills = ListElement(
        type="List",
        category_name="Languages",
        items="Go, Python, C++, SQL, JavaScript"
    )
    STORE.add_element(skills_section.id, skills)

    print("✅ Canned resume loaded into store.")
    return STORE.resume


if __name__ == "__main__":
    resume = populate_canned_resume()
    print(resume.model_dump_json(indent=2))