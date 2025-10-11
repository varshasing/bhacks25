package models

// Resume is the top-level structure holding all data for a single resume draft.
type Resume struct {
	PersonalDetails InfoElement `json:"personalDetails"` // Fixed, singular section

	// Sections is a slice of all flexible content blocks (Education, Work, Projects, etc.)
	// The order in this slice determines the order on the final LaTeX resume.
	Sections map[int]Section `json:"sections"` //change to map of section id->section object
}

// Section represents a major block of the resume (e.g., Work Experience, Education).
type Section struct {
	ID    int    `json:"id"`    // Unique identifier for section type (e.g., 1=Work, 2=Education)
	Name  string `json:"name"`  // Display name (e.g., "Work Experience", "Projects")
	InUse bool   `json:"inUse"` // Flag to determine if this section should be rendered

	// Elements holds all the specific items within this section.
	// This uses the Element interface for polymorphism.
	Elements map[int]Element `json:"elements"` //change to map of element id->element object
}

// Element is a marker interface satisfied by all concrete item types
// (Experience, Education, Skills, etc.) allowing them to be grouped together.
type Element interface {
	GetID() int
	GetType() string
}

// InfoElement holds the user's contact and personal links.
type InfoElement struct {
	Name     string `json:"name"`
	Phone    string `json:"phone"`
	Email    string `json:"email"`
	LinkedIn string `json:"linkedin"`
	Website  string `json:"website"` // Optional personal website
	Location string `json:"location"`
	Link     string `json:"link"` // Optional link to github, etc
}

// EducationElement holds academic details.
type EducationElement struct {
	ID        int      `json:"id"`
	School    string   `json:"school"`
	Degree    string   `json:"degree"` // e.g., "B.S. Computer Science"
	GPA       string   `json:"gpa"`    // Optional
	Location  string   `json:"location"`
	StartDate string   `json:"startDate"` // e.g., "Jan 2022"
	EndDate   string   `json:"endDate"`   // e.g., "Dec 2023" or "Expected May 2024"
	InUse     bool     `json:"inUse"`
	Classes   []string `json:"classes"` // Optional list of relevant coursework
}

func (e EducationElement) GetID() int {
	return e.ID
}

func (e EducationElement) GetType() string {
	return "Education"
}

// ExperienceElement is used for both Work Experience
type ExperienceElement struct {
	ID           int      `json:"id"`           // Unique ID within its section
	Title        string   `json:"title"`        // Role Name
	Organization string   `json:"organization"` // Company/Client Name
	Location     string   `json:"location"`
	StartDate    string   `json:"startDate"`    // e.g., "Jan 2022" (use string for simplicity)
	EndDate      string   `json:"endDate"`      // e.g., "Dec 2023" or "Present"
	Descriptions []string `json:"descriptions"` // List of bullet points
	InUse        bool     `json:"inUse"`        // Flag for manual/auto selection
}

func (e ExperienceElement) GetID() int {
	return e.ID
}

func (e ExperienceElement) GetType() string {
	return "Experience"
}

// ProjectElement holds details about personal or academic projects.
type ProjectElement struct {
	ID           int      `json:"id"`           // Unique ID within its section
	Title        string   `json:"title"`        // Project Name
	StartDate    string   `json:"startDate"`    // e.g., "Jan 2022" (use string for simplicity)
	EndDate      string   `json:"endDate"`      // e.g., "Dec 2023" or "Present"
	Descriptions []string `json:"descriptions"` // List of bullet points
	Link         string   `json:"link"`         // Optional project URL
	InUse        bool     `json:"inUse"`        // Flag for manual/auto selection
}

func (e ProjectElement) GetID() int {
	return e.ID
}

func (e ProjectElement) GetType() string {
	return "Project"
}

// ListElement is a flexible structure for categories of items (e.g., Skills, Awards).
type ListElement struct {
	ID           int    `json:"id"`
	CategoryName string `json:"categoryName"` // e.g., "Languages", "Databases", "Leadership Roles"
	Items        string `json:"items"`        // The actual list of items/skills
	InUse        bool   `json:"inUse"`
}

func (e ListElement) GetID() int {
	return e.ID
}

func (e ListElement) GetType() string {
	return "List"
}
