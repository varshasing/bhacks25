<script setup>
import { ref, onMounted } from 'vue';
import BaseSection from './components/BaseSection.vue';
import PersonalInfo from './components/sections/PersonalInfo.vue';
import EducationInfo from './components/sections/EducationInfo.vue';
import { parseResumeData, extractEducationElements } from './utils/resumeParser.js';

// Initialize state
const personalDetails = ref({
  name: '',
  phone: '',
  email: '',
  location: '',
  linkedin: '',
  website: '',
  link: '',
  inUse: true
});

const sections = ref([]);
const educationItems = ref([]);
const isFormOpen = ref(false);

// New section form state
const newSection = ref({
  name: '',
  descriptions: 'ListElement',
});

// Options for the Dropdown Selector (Must match the expected BaseSection 'sectionType' prop)
const sectionOptions = [
  { descriptions: 'ListElement', label: 'Simple List/Skills' },
  { descriptions: 'ExperienceElement', label: 'Work/Project Experience' },
];

// Function to load and parse resume data from API
function loadResumeData() {
  // This would typically be a fetch call to your API
  // For now, we'll use a sample response
  const apiResponse = {
    "sections": {
      "98a267c1-5c42-4a0e-9db4-c03a0978985f": {
        "id": "98a267c1-5c42-4a0e-9db4-c03a0978985f",
        "name": "Education",
        "inUse": true,
        "elements": {
          "5d9258be-58af-4da8-90ec-8e05a6b44312": {
            "id": "5d9258be-58af-4da8-90ec-8e05a6b44312",
            "inUse": true,
            "type": "Education",
            "school": "Example University",
            "degree": "Bachelor of Science in Computer Science",
            "gpa": "3.8/4.0",
            "location": "San Francisco, CA",
            "start_date": "2018",
            "end_date": "2022",
            "classes": "Data Structures, Algorithms, Operating Systems"
          }
        }
      },
      "abcdef12-3456-7890-abcd-ef1234567890": {
        "id": "abcdef12-3456-7890-abcd-ef1234567890",
        "name": "Experience",
        "inUse": true,
        "elements": {
          "12345678-9abc-def0-1234-56789abcdef0": {
            "id": "12345678-9abc-def0-1234-56789abcdef0",
            "inUse": true,
            "type": "Experience",
            "title": "Software Engineer Intern",
            "organization": "Tech Company",
            "location": "Remote",
            "startDate": "May 2021",
            "endDate": "August 2021",
            "descriptions": ["Worked on feature development"],
            "sectionType": "ExperienceElement"
          }
        }
      },
      "skills123-4567-8901-abcd-ef1234567890": {
        "id": "skills123-4567-8901-abcd-ef1234567890",
        "name": "Skills",
        "inUse": true,
        "elements": {
          "skills001-9abc-def0-1234-56789abcdef0": {
            "id": "skills001-9abc-def0-1234-56789abcdef0",
            "inUse": true,
            "type": "List",
            "categoryName": "Programming Languages",
            "items": "JavaScript, Python, Java, C++",
            "sectionType": "ListElement"
          }
        }
      }
    },
    "personal_details": {
      "name": "Jane Doe",
      "phone": "(555) 555-1234",
      "email": "jane.doe@example.com",
      "location": "New York, NY",
      "linkedin": "linkedin.com/in/janedoe",
      "website": "janedoe.dev",
      "link": "github.com/janedoe"
    }
  };

  // Parse the API data using our utility
  const parsedData = parseResumeData(apiResponse);

  // Update personal details
  personalDetails.value = parsedData.personalDetails;

  // Extract education elements
  const extractedEducation = extractEducationElements(parsedData.sections);
  educationItems.value = extractedEducation;

  // Filter out sections that are now empty after extracting education elements
  const filteredSections = parsedData.sections
    .map(section => {
      // For each section, filter out education elements
      return {
        ...section,
        elements: section.elements.filter(element =>
          !element.school && element.type !== 'Education'
        )
      };
    })
    .filter(section => section.elements.length > 0);

  // Update sections state
  sections.value = filteredSections;

  console.log('Resume data loaded:', {
    personalDetails: personalDetails.value,
    educationItems: educationItems.value,
    sections: sections.value
  });
}

// Load data when component mounts
onMounted(() => {
  loadResumeData();
});

// Event handlers for personal info
function handlePersonalInfoUpdate(updatedInfo) {
  console.log('Personal info updated:', updatedInfo);
  // Updates happen automatically via v-model
}

// Event handlers for education items
function handleEducationAdd(newItem) {
  console.log('Education item added:', newItem);
  // Updates already happen automatically via v-model
}

function handleEducationEdit(editedItem) {
  console.log('Education item edited:', editedItem);
  // Updates already happen automatically via v-model
}

function handleEducationDelete(itemId) {
  console.log('Education item deleted:', itemId);
  // Updates already happen automatically via v-model
}

// Section form handlers
function openForm(descriptions) {
  newSection.value = { name: '', descriptions };
  isFormOpen.value = true;
}

function addSection() {
  const name = newSection.value.name.trim();
  const descriptions = newSection.value.descriptions;

  if (!name || !descriptions) {
    alert("Please enter a section name and select a section type.");
    return;
  }

  // Create a new section with the proper sectionType
  sections.value.push({
    id: Date.now().toString(),
    name: name,
    sectionType: descriptions, // This matches the component name
    inUse: true,
    elements: []
  });

  isFormOpen.value = false;
  console.log(`Added new section: ${name} (type: ${descriptions})`);
}

function cancelForm() {
  isFormOpen.value = false;
}
</script>

<template>
  <div class="page-container">
    <div class="sections-list-wrapper">
      <!-- Personal Info Component -->
      <PersonalInfo v-model="personalDetails" title="Personal Information"
        @update:modelValue="handlePersonalInfoUpdate" />

      <!-- Education Component with fixed configuration -->
      <EducationInfo v-model="educationItems" sectionName="Education" itemName="Education" :startInEditMode="true"
        :requireLocation="true" @add="handleEducationAdd" @edit="handleEducationEdit" @delete="handleEducationDelete" />

      <!-- Other Sections -->
      <template v-if="sections.length === 0">
        <p v-if="!isFormOpen" class="placeholder-message">
          Click the button below to start creating your resume sections.
        </p>
      </template>

      <div v-else class="section-items">
        <div v-for="section in sections" :key="section.id" class="section-wrapper">
          <BaseSection :name="section.name" :sectionType="section.sectionType" :elements="section.elements"
            :inUse="section.inUse" />
        </div>
      </div>
    </div>

    <!-- New Section Form -->
    <div v-if="isFormOpen" class="input-form-container">
      <h3 class="form-title">Define New Section</h3>

      <div class="input-group">
        <label for="section-descriptions-display">Section Type:</label>
        <input type="text" :value="sectionOptions.find(opt => opt.descriptions === newSection.descriptions)?.label"
          class="form-input" disabled>
      </div>

      <div class="input-group">
        <label for="section-name-input">Section Name:</label>
        <input id="section-name-input" type="text" v-model="newSection.name" @keyup.enter="addSection"
          placeholder="e.g., Experience, Projects, Skills" class="form-input" />
      </div>

      <div class="form-actions">
        <button type="button" class="btn btn-cancel" @click="cancelForm">Cancel</button>
        <button type="submit" class="btn btn-submit" @click="addSection">Add Section</button>
      </div>
    </div>

    <!-- Add Section Button -->
    <div v-else class="bottom-action-bar">
      <div class="add-menu-container">
        <button class="add-button">
          <span class="icon">+</span> Define New Section
        </button>

        <div class="dropdown-menu">
          <div class="dropdown-title">Choose Section Type:</div>
          <div v-for="option in sectionOptions" :key="option.descriptions" class="dropdown-item"
            @click="openForm(option.descriptions)">
            {{ option.label }}
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
/*
|----------------------------------------------------------
| GENERAL STYLES (MONOCHROMATIC/CLEAN UI)
|----------------------------------------------------------
*/
.page-container {
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  max-width: 800px;
  margin: 40px auto;
  padding: 30px;
  background-color: #ffffff;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
}

h1 {
  font-size: 2em;
  font-weight: 700;
  color: #343a40;
  margin: 0;
}

.placeholder-message {
  padding: 30px;
  text-align: center;
  color: #6c757d;
  background-color: #fff;
  border-radius: 8px;
  border: 1px dashed #ced4da;
}

.section-items {
  display: flex;
  flex-direction: column;
  gap: 20px;
  margin-bottom: 20px;
}

/*
|----------------------------------------------------------
| HOVER AND BUTTON STYLES
|----------------------------------------------------------
*/
.bottom-action-bar {
  display: flex;
  justify-content: flex-start;
  padding-top: 15px;
}

.add-button {
  background-color: #ffffff;
  color: #555;
  border: 1.5px solid #ddd;
  border-radius: 5px;
  padding: 8px 15px;
  margin-right: 15px;
  font-size: 0.95em;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 5px;
  transition: background-color 0.2s ease, border-color 0.2s ease;
}

.add-button:hover {
  background-color: #e5e5e5;
  border-color: #ccc;
}

.add-button .icon {
  font-size: 1.2em;
  font-weight: bold;
}

.add-menu-container {
  position: relative;
}

.dropdown-menu {
  position: absolute;
  top: 100%;
  left: 0;
  z-index: 20;
  min-width: 280px;
  background: #ffffff;
  border: 1px solid #ced4da;
  border-radius: 4px;
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
  margin-top: 5px;
  overflow: hidden;
  visibility: hidden;
  opacity: 0;
  transform: translateY(-5px);
  transition: opacity 0.2s, visibility 0.2s, transform 0.2s;
}

/* Show on hover */
.add-menu-container:hover .dropdown-menu {
  visibility: visible;
  opacity: 1;
  transform: translateY(0);
}

.dropdown-title {
  padding: 10px 15px;
  font-size: 0.85em;
  font-weight: 600;
  color: #6c757d;
  border-bottom: 1px solid #e9ecef;
}

.dropdown-item {
  padding: 10px 15px;
  font-size: 0.95em;
  color: #343a40;
  cursor: pointer;
  transition: background-color 0.15s;
}

.dropdown-item:hover {
  background-color: #f0f0f0;
}

/*
|----------------------------------------------------------
| FORM STYLES (MONOCHROMATIC)
|----------------------------------------------------------
*/
.input-form-container {
  border: 1px solid #ced4da;
  border-radius: 4px;
  padding: 30px;
  margin-bottom: 20px;
  background-color: #f8f9fa;
}

.form-title {
  font-size: 1.2em;
  color: #343a40;
  font-weight: 700;
  border-bottom: 1px solid #e9ecef;
  padding-bottom: 15px;
  margin-top: 0;
  margin-bottom: 25px;
}

.input-group {
  margin-bottom: 18px;
}

label {
  display: block;
  font-size: 0.9em;
  font-weight: 600;
  color: #495057;
  margin-bottom: 6px;
}

.form-input {
  width: 100%;
  padding: 10px;
  border: 1px solid #ced4da;
  border-radius: 4px;
  box-sizing: border-box;
  font-size: 1em;
}

.form-input:focus {
  border-color: #adb5bd;
  outline: none;
  box-shadow: 0 0 0 3px rgba(173, 181, 189, 0.25);
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  margin-top: 20px;
}

.btn {
  padding: 10px 20px;
  border-radius: 4px;
  font-weight: 500;
  cursor: pointer;
}

.btn-cancel {
  background-color: #ffffff;
  color: #343a40;
  border: 1px solid #ced4da;
}

.btn-submit {
  background-color: #343a40;
  color: white;
  border: none;
}

.btn-submit:hover {
  background-color: #495057;
}
</style>
