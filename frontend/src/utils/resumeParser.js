/**
 * Parses the API JSON format into the format expected by Vue components
 * @param {Object} apiData - The JSON data from the API
 * @returns {Object} The parsed data with sections as arrays and formatted personal details
 */
export function parseResumeData(apiData) {
  if (!apiData) return { personalDetails: getEmptyPersonalDetails(), sections: [] };

  return {
    personalDetails: parsePersonalDetails(apiData.personal_details),
    sections: parseSections(apiData.sections)
  };
}

/**
 * Parse the personal details from API format to component format
 */
function parsePersonalDetails(details) {
  if (!details) return getEmptyPersonalDetails();

  return {
    name: details.name || '',
    phone: details.phone || '',
    email: details.email || '',
    location: details.location || '',
    linkedin: details.linkedin || '',
    website: details.website || '',
    link: details.link || '',
    inUse: true // Default to true if not specified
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
 */
function parseSections(sectionsObj) {
  if (!sectionsObj) return [];

  // Convert object of sections to array
  return Object.values(sectionsObj).map(section => {
    return {
      id: section.id,
      name: section.name || '',
      inUse: section.inUse !== false,
      // Convert elements object to array and parse by type
      elements: parseElements(section.elements || {})
    };
  });
}

/**
 * Parse elements object (keyed by ID) into an array of elements
 */
function parseElements(elementsObj) {
  if (!elementsObj) return [];

  return Object.values(elementsObj).map(element => {
    // Determine element type and parse accordingly
    switch (element.type) {
      case 'Education':
        return parseEducationElement(element);
      case 'Experience':
        return parseExperienceElement(element);
      default:
        // For unknown types, return as is with basic formatting
        return {
          id: element.id,
          inUse: element.inUse !== false,
          ...element
        };
    }
  });
}

/**
 * Parse an education element from API format to component format
 */
function parseEducationElement(element) {
  const isCurrentlyStudying = element.end_date === 'Present';

  return {
    id: element.id,
    inUse: element.inUse !== false,
    school: element.school || '',
    degree: element.degree || '',
    gpa: element.gpa || '',
    location: element.location || '',
    startDate: element.start_date || '',
    endDate: isCurrentlyStudying ? '' : (element.end_date || ''),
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
    id: element.id,
    inUse: element.inUse !== false,
    title: element.title || '',
    organization: element.organization || '',
    location: element.location || '',
    startDate: element.startDate || element.start_date || '',
    endDate: element.endDate || element.end_date || '',
    descriptions: Array.isArray(element.descriptions)
      ? element.descriptions
      : (element.description ? [element.description] : ['']),
    isEditing: false,
    sectionType: 'ExperienceElement' // This needs to match the component name
  };
}

/**
 * Extract just the education elements from all sections
 * @param {Array} sections - The parsed sections array
 * @returns {Array} Array of education elements
 */
export function extractEducationElements(sections) {
  const educationElements = [];

  sections.forEach(section => {
    if (section.elements) {
      const educations = section.elements.filter(el =>
        el.school !== undefined || (el.type && el.type === 'Education')
      );
      educationElements.push(...educations);
    }
  });

  return educationElements;
}
