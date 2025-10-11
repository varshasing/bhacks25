package store

import (
	"errors"
	"fmt"
	"sync"

	"github.com/varshasing/bhacks25/backend/internal/models"
)

var (
	ErrNotFound        = errors.New("resource not found")
	ErrSectionNotFound = errors.New("section not found")
	ErrElementNotFound = errors.New("element not found")
)

// InMemoryStore holds the single active resume and a mutex for thread-safe access.
type InMemoryStore struct {
	Resume           models.Resume
	lock             sync.RWMutex
	sectionIDCounter int
	elementIDCounter int
}

var ResumeStore = &InMemoryStore{}

// =========================================================================
//                             ID COUNTER LOGIC
// =========================================================================

// GetNextSectionID generates and increments the section ID counter.
func (s *InMemoryStore) GetNextSectionID() int {
	s.lock.Lock()
	defer s.lock.Unlock()
	id := s.sectionIDCounter
	s.sectionIDCounter++
	return id
}

// GetNextElementID generates and increments the element ID counter.
// NOTE: We start element IDs higher (e.g., 1000) to ensure they never collide with Section IDs.
func (s *InMemoryStore) GetNextElementID() int {
	s.lock.Lock()
	defer s.lock.Unlock()

	// Check if this is the first time running the element counter
	// (we can start it high, e.g., 1000, to visually distinguish from section IDs)
	if s.elementIDCounter == 0 {
		s.elementIDCounter = 1000
	}

	id := s.elementIDCounter
	s.elementIDCounter++
	return id
}

// =========================================================================
//                             RESUME OPERATIONS
// =========================================================================

// initializa new, blank resume
func (s *InMemoryStore) CreateResume() models.Resume {
	s.lock.Lock()
	defer s.lock.Unlock()

	s.Resume = models.Resume{
		PersonalDetails: models.InfoElement{},
		Sections:        make(map[int]models.Section),
	}
	s.sectionIDCounter = 1
	s.elementIDCounter = 0

	return s.Resume
}

// get the current resume
func (s *InMemoryStore) GetResume() (models.Resume, error) {
	s.lock.RLock()
	defer s.lock.RUnlock()

	if s.Resume.Sections == nil {
		return models.Resume{}, ErrNotFound
	}
	return s.Resume, nil
}

// =========================================================================
//                           PERSONAL DETAILS OPERATIONS
// =========================================================================

// update personal details section
func (s *InMemoryStore) UpdatePersonalDetails(info models.InfoElement) models.InfoElement {
	s.lock.Lock()
	defer s.lock.Unlock()

	s.Resume.PersonalDetails = info
	return s.Resume.PersonalDetails
}

// =========================================================================
//                             SECTION OPERATIONS
// =========================================================================

// add a new section to the resume
func (s *InMemoryStore) AddSection(newSection models.Section) models.Section {
	s.lock.Lock()
	defer s.lock.Unlock()

	newSection.ID = s.sectionIDCounter // Assign the generated ID
	s.sectionIDCounter++

	// Ensure the Elements map is initialized before storing
	if newSection.Elements == nil {
		newSection.Elements = make(map[int]models.Element)
	}

	s.Resume.Sections[newSection.ID] = newSection
	return newSection
}

// UpdateSectionMetadata updates the Name and InUse fields of an existing section.
func (s *InMemoryStore) UpdateSectionMetadata(id int, name string, inUse bool) error {
	s.lock.Lock()
	defer s.lock.Unlock()

	// Check if section exists
	existingSection, ok := s.Resume.Sections[id]
	if !ok {
		return ErrSectionNotFound
	}

	// Update metdadata fields
	existingSection.Name = name
	existingSection.InUse = inUse

	s.Resume.Sections[id] = existingSection
	return nil
}

// DeleteSection removes a section from the resume by ID.
func (s *InMemoryStore) DeleteSection(id int) error {
	s.lock.Lock()
	defer s.lock.Unlock()

	if _, ok := s.Resume.Sections[id]; !ok {
		return ErrSectionNotFound
	}

	// Delete the key from the map
	delete(s.Resume.Sections, id)
	return nil
}

// =========================================================================
//                             ELEMENT OPERATIONS
// =========================================================================

// AddElement generates an ID for a new element and adds it to the specified section.
func (s *InMemoryStore) AddElement(sectionID int, newElement models.Element) (models.Element, error) {
	s.lock.Lock()
	defer s.lock.Unlock()

	section, ok := s.Resume.Sections[sectionID]
	if !ok {
		return nil, ErrSectionNotFound
	}

	// Get the generated element ID
	newID := s.GetNextElementID()

	switch v := newElement.(type) {
	case models.EducationElement:
		v.ID = newID
		section.Elements[newID] = v
	case models.ExperienceElement:
		v.ID = newID
		section.Elements[newID] = v
	case models.ProjectElement:
		v.ID = newID
		section.Elements[newID] = v
	case models.ListElement:
		v.ID = newID
		section.Elements[newID] = v
	default:
		return nil, fmt.Errorf("unsupported element type: %T", newElement)
	}

	// Store the updated section back into the resume map
	s.Resume.Sections[sectionID] = section

	// Return the new element object (it now holds the generated ID)
	return section.Elements[newID], nil
}

// UpdateElement replaces an existing element within a section with new data.
func (s *InMemoryStore) UpdateElement(sectionID int, elementID int, newElement models.Element) (models.Element, error) {
	s.lock.Lock()
	defer s.lock.Unlock()

	section, ok := s.Resume.Sections[sectionID]
	if !ok {
		return nil, ErrSectionNotFound
	}

	if _, ok := section.Elements[elementID]; !ok {
		return nil, ErrElementNotFound
	}

	// Ensure the incoming element object has the correct ID
	if newElement.GetID() != elementID {
		return nil, errors.New("element ID in payload does not match ID in path")
	}

	// Handle Polymorphism: Store the new, updated element
	// We use the same type switch as AddElement, but we do NOT generate a new ID.
	// The received element (newElement) is stored directly into the map.
	switch newElement.GetType() {
	case "Education":
		if _, ok := newElement.(models.EducationElement); !ok {
			return nil, fmt.Errorf("element type mismatch: expected Education")
		}
	case "Experience":
		if _, ok := newElement.(models.ExperienceElement); !ok {
			return nil, fmt.Errorf("element type mismatch: expected Experience")
		}
	case "Project":
		if _, ok := newElement.(models.ProjectElement); !ok {
			return nil, fmt.Errorf("element type mismatch: expected Project")
		}
	case "List":
		if _, ok := newElement.(models.ListElement); !ok {
			return nil, fmt.Errorf("element type mismatch: expected List")
		}
	default:
		return nil, fmt.Errorf("unsupported element type: %s", newElement.GetType())
	}

	// Update the element in the section's Elements map
	section.Elements[elementID] = newElement
	// Save the updated section back to the resume map
	s.Resume.Sections[sectionID] = section

	return section.Elements[elementID], nil
}

// DeleteElement removes an element from the specified section by ID.
func (s *InMemoryStore) DeleteElement(sectionID int, elementID int) error {
	s.lock.Lock()
	defer s.lock.Unlock()

	section, ok := s.Resume.Sections[sectionID]
	if !ok {
		return ErrSectionNotFound
	}

	if _, ok := section.Elements[elementID]; !ok {
		return ErrElementNotFound
	}

	delete(section.Elements, elementID)

	// Store the modified section back into the resume map
	s.Resume.Sections[sectionID] = section
	return nil
}
