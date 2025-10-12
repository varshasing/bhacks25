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
 */
function parseSections(sectionsObj) {
  if (!sectionsObj) return [];

  // Convert object of sections to array
  return Object.values(sectionsObj).map(section => {
    return {
      id: section.id || generateId(),
      name: section.name || '',
      inUse: section.inUse !== false,
      sectionType: getSectionType(section), // Add section type based on content
      // Convert elements object to array and parse by type
      elements: parseElements(section.elements || {})
    };
  });
}

/**
 * Determine the section type based on its content
 */
function getSectionType(section) {
  if (!section.elements) return 'ListElement';

  // Check first element type or use name to determine section type
  const elements = Object.values(section.elements);
  if (elements.length > 0) {
    if (elements[0].type === 'Education' || elements[0].school) return 'Education';
    if (elements[0].type === 'Experience' || elements[0].organization || elements[0].title) return 'ExperienceElement';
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
 */
function parseElements(elementsObj) {
  if (!elementsObj) return [];

  return Object.values(elementsObj).map(element => {
    // Determine element type and parse accordingly
    if (element.type === 'Education' || element.school) {
      return parseEducationElement(element);
    } else if (element.type === 'Experience' || element.organization || element.title) {
      return parseExperienceElement(element);
    } else {
      // Default to list element
      return parseListElement(element);
    }
  });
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
    startDate: element.start_date || element.startDate || '',
    endDate: isCurrentlyStudying ? '' : (element.end_date || element.endDate || ''),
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
