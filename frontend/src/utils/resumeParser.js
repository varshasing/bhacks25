/**
 * Parses the API JSON format into the format expected by Vue components
 * Improved section ID handling to ensure proper functionality
 */
export function parseResumeData(apiData) {
  if (!apiData) return { personalDetails: getEmptyPersonalDetails(), sections: [] };

  console.log('[resumeParser] Parsing raw API data:', apiData);

  const parsedData = {
    personalDetails: parsePersonalDetails(apiData.personal_details),
    sections: parseSections(apiData.sections)
  };

  // Log sections with their IDs for debugging
  console.log('[resumeParser] Parsed sections with IDs:',
    parsedData.sections.map(s => ({ id: s.id, name: s.name })));

  return parsedData;
}

/**
 * Parse the personal details from API format to component format
 */
function parsePersonalDetails(details) {
  // Handle empty object case from API
  if (!details || Object.keys(details).length === 0) {
    return getEmptyPersonalDetails();
  }

  return {
    name: details.name || '',
    phone: details.phone || '',
    email: details.email || '',
    location: details.location || '',
    linkedin: details.linkedin || '',
    website: details.website || '',
    link: details.link || '',
    inUse: details.inUse !== false // Default to true if not specified
  };
}

/**
 * Returns an empty personal details object with default values
 */
function getEmptyPersonalDetails() {
  return {
    name: '',
    phone: '',
    email: '',
    location: '',
    linkedin: '',
    website: '',
    link: '',
    inUse: true
  };
}

/**
 * Parse sections object (keyed by ID) into an array of sections
 * With improved ID handling
 */
function parseSections(sectionsObj) {
  // Handle empty object case from API
  if (!sectionsObj || Object.keys(sectionsObj).length === 0) {
    console.log('[resumeParser] No sections found in API data');
    return [];
  }

  console.log('[resumeParser] Raw sections object:', sectionsObj);

  // Convert object of sections to array - ensure IDs are preserved
  const sections = Object.entries(sectionsObj).map(([id, section]) => {
    // Ensure ID is properly set from the object key
    const parsedSection = {
      id: id, // Explicitly use the key as ID
      name: section.name || '',
      inUse: section.inUse !== false,
      sectionType: getSectionType(section), // Add section type based on content
      // Convert elements object to array and parse by type
      elements: parseElements(section.elements || {}, id)
    };

    console.log(`[resumeParser] Parsed section "${section.name}" with ID: ${id}`);
    return parsedSection;
  });

  return sections;
}

/**
 * Determine the section type based on its content
 */
function getSectionType(section) {
  if (!section.elements || Object.keys(section.elements).length === 0) {
    // If no elements, infer from section name
    const name = section.name ? section.name.toLowerCase() : '';
    if (name.includes('education')) return 'EducationElement';
    if (name.includes('experience') || name.includes('work') || name.includes('project')) return 'ExperienceElement';
    return 'ListElement';
  }

  // Check first element type or use name to determine section type
  const elements = Object.values(section.elements);
  if (elements.length > 0) {
    const firstElement = elements[0];
    if (firstElement.type === 'Education' || firstElement.school) return 'EducationElement';
    if (firstElement.type === 'Experience' || firstElement.organization || firstElement.company || firstElement.title) return 'ExperienceElement';
  }

  // Infer from section name as fallback
  const name = section.name ? section.name.toLowerCase() : '';
  if (name.includes('education')) return 'Education';
  if (name.includes('experience') || name.includes('work') || name.includes('project')) return 'ExperienceElement';

  // Default to list element
  return 'ListElement';
}

/**
 * Parse elements object (keyed by ID) into an array of elements
 * With improved section ID tracking
 */
function parseElements(elementsObj, sectionId) {
  // Handle empty object case from API
  if (!elementsObj || Object.keys(elementsObj).length === 0) {
    return [];
  }

  // Parse each element with its ID from the object key
  return Object.entries(elementsObj).map(([elementId, element]) => {
    // Ensure element has its ID
    element.id = elementId;

    // Add sectionId to each element for API calls
    const parsedElement = parseElementByType(element);
    parsedElement.sectionId = sectionId;

    return parsedElement;
  });
}

/**
 * Parse element by its type
 */
function parseElementByType(element) {
  if (element.type === 'Education' || element.school) {
    return parseEducationElement(element);
  } else if (element.type === 'Experience' || element.organization || element.company || element.title) {
    return parseExperienceElement(element);
  } else {
    // Default to list element
    return parseListElement(element);
  }
}

/**
 * Parse an education element from API format to component format
 */
function parseEducationElement(element) {
  const isCurrentlyStudying = element.end_date === 'Present' || element.endDate === 'Present';

  return {
    id: element.id || generateId(),
    inUse: element.inUse !== false,
    type: 'Education',
    school: element.school || '',
    degree: element.degree || '',
    gpa: element.gpa || '',
    location: element.location || '',
    startDate: element.startDate || element.start_date || '',
    endDate: isCurrentlyStudying ? '' : (element.endDate || element.end_date || ''),
    currentlyStudying: isCurrentlyStudying,
    classes: element.classes || '',
    isEditing: false // Default not editing
  };
}

/**
 * Parse an experience element from API format to component format
 */
function parseExperienceElement(element) {
  return {
    id: element.id || generateId(),
    inUse: element.inUse !== false,
    type: 'Experience',
    title: element.title || element.position || '',
    organization: element.organization || element.company || '',
    location: element.location || element.cityState || '',
    startDate: element.startDate || element.start_date || '',
    endDate: element.endDate || element.end_date || '',
    descriptions: Array.isArray(element.descriptions)
      ? element.descriptions
      : Array.isArray(element.description)
        ? element.description
        : element.description ? [element.description] : [''],
    isEditing: false,
    sectionType: 'ExperienceElement' // This needs to match the component name
  };
}

/**
 * Parse a list element from API format to component format
 */
function parseListElement(element) {
  return {
    id: element.id || generateId(),
    inUse: element.inUse !== false,
    type: 'List',
    categoryName: element.categoryName || element.category || element.title || '',
    items: element.items || element.content || '',
    isEditing: false,
    sectionType: 'ListElement'
  };
}

/**
 * Generate a random ID for new elements
 */
function generateId() {
  return Math.random().toString(36).substring(2, 15) + Math.random().toString(36).substring(2, 15);
}

/**
 * Extracts education elements from sections
 */
export function extractEducationElements(sections) {
  const educationElements = [];

  console.log('Extracting education elements from sections:', sections);

  sections.forEach(section => {
    // Find education section or sections with education elements
    if (section.name.toLowerCase().includes('education') ||
        section.elements.some(el => el.type === 'Education' || el.school)) {

      // Process the elements in this section
      section.elements.forEach(element => {
        if (element.type === 'Education' || element.school) {
          // Convert the API format to the component format
          const educationElement = {
            id: element.id,
            school: element.school || '',
            degree: element.degree || '',
            location: element.location || '',
            startDate: element.start_date || '',
            endDate: element.end_date || '',
            currentlyStudying: element.end_date === 'Present' || element.endDate === 'Present',
            gpa: element.gpa || '',
            classes: element.classes || '',
            inUse: element.inUse !== undefined ? element.inUse : true,
            isEditing: false,
            type: 'EducationElement',
            // Important: preserve the section ID for API calls
            sectionId: section.id
          };

          educationElements.push(educationElement);
          console.log('Added education element:', educationElement);
        }
      });
    }
  });

  console.log('Extracted education elements:', educationElements);
  return educationElements;
}

/**
 * Extract experience elements from all sections
 * @param {Array} sections - The parsed sections array
 * @returns {Array} Array of experience elements
 */
export function extractExperienceElements(sections) {
  const experienceElements = [];

  sections.forEach(section => {
    if (section.elements) {
      const experiences = section.elements.filter(el =>
        el.organization !== undefined || el.title !== undefined ||
        (el.type && el.type === 'Experience')
      );
      experienceElements.push(...experiences);
    }
  });

  return experienceElements;
}

/**
 * Find or create an education section
 */
export function findOrCreateEducationSection(sections) {
  // Try to find an education section
  let educationSection = sections.find(section =>
    section.name.toLowerCase().includes('education') ||
    section.sectionType === 'EducationElement'
  );

  // If no education section, create one
  if (!educationSection) {
    console.log('[resumeParser] Creating new education section');

    educationSection = {
      id: `education-${Date.now()}-${Math.random().toString(36).substr(2, 9)}`,
      name: 'Education',
      sectionType: 'EducationElement',
      inUse: true,
      elements: []
    };

    // Add to sections array
    sections.push(educationSection);
  } else {
    // Mark existing as education type
    educationSection.sectionType = 'EducationElement';
  }

  return educationSection;
}

/**
 * Ensure all sections have valid IDs and correct section types
 */
export function validateAndFixSections(sections) {
  if (!sections || !Array.isArray(sections)) {
    return [];
  }

  return sections.map(section => {
    // Ensure ID exists
    if (!section.id) {
      section.id = `section-${Date.now()}-${Math.random().toString(36).substr(2, 9)}`;
      console.warn(`Generated missing ID for section "${section.name}": ${section.id}`);
    }

    // Fix section types based on name if not already set
    if (!section.sectionType) {
      const name = section.name.toLowerCase();
      if (name.includes('education')) {
        section.sectionType = 'EducationElement';
      } else if (name.includes('experience') || name.includes('work')) {
        section.sectionType = 'ExperienceElement';
      } else if (name.includes('project')) {
        section.sectionType = 'ExperienceElement';
      } else if (name.includes('skill')) {
        section.sectionType = 'ListElement';
      } else {
        section.sectionType = 'ListElement'; // Default
      }
    }

    return section;
  });
}

