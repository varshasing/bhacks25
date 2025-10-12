<script setup>
import { ref, onMounted } from 'vue';
import axios from 'axios';
import BaseSection from './components/BaseSection.vue';
import PersonalInfo from './components/sections/PersonalInfo.vue';
import EducationInfo from './components/sections/EducationInfo.vue';
import ResumePreview from './components/ResumePreview.vue';
import { parseResumeData } from './utils/resumeParser.js';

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

const educationItems = ref([]);
const sections = ref([]);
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
  { descriptions: 'EducationElement', label: 'Education' }
];

// Helper function to get empty personal details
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

// Function to load and parse resume data from API
async function loadResumeData() {
  try {
    console.log('[App] Fetching resume data from API...');
    const response = await axios.get('/api/v1/resume');
    const apiResponse = response.data;

    console.log('[App] Raw API Response Object:', apiResponse);

    // Handle empty response
    if (!apiResponse || !apiResponse.sections) {
      personalDetails.value = getEmptyPersonalDetails();
      educationItems.value = [];
      sections.value = [];
      return;
    }

    // Parse the API data
    const parsedData = parseResumeData(apiResponse);

    // Update personal details
    personalDetails.value = parsedData.personalDetails;

    // Extract education items
    educationItems.value = parsedData.educationItems || [];

    // Update sections (excluding education since it's handled separately)
    sections.value = parsedData.sections || [];

    console.log('[App] Loaded data successfully');

  } catch (error) {
    console.error('[App] Error loading resume data:', error);
    personalDetails.value = getEmptyPersonalDetails();
    educationItems.value = [];
    sections.value = [];
  }
}

// Mount hook
onMounted(async () => {
  await loadResumeData();
});

// Event handlers for personal info
function handlePersonalInfoUpdate(updatedInfo) {
  console.log('Personal info updated:', updatedInfo);
  // Updates happen automatically via v-model
}

// Education event handlers
function handleEducationAdd(newItem) {
  educationItems.value.push(newItem);
}

function handleEducationEdit(index, updatedItem) {
  educationItems.value[index] = updatedItem;
}

function handleEducationDelete(index) {
  educationItems.value.splice(index, 1);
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

  try {
    // Create a new section object for the API
    const sectionData = {
      name: name,
      inUse: true,
      elements: {}
    };

    // Send the new section to the API
    axios.post('/api/v1/section', sectionData)
      .then(response => {
        const newSectionFromApi = response.data;

        // Add the section to the UI with the proper sectionType
        sections.value.push({
          id: newSectionFromApi.id,
          name: newSectionFromApi.name,
          sectionType: descriptions, // This matches the component name
          inUse: newSectionFromApi.inUse,
          elements: []
        });

        isFormOpen.value = false;
        console.log(`Added new section: ${name} (type: ${descriptions}), ID: ${newSectionFromApi.id}`);
      })
      .catch(error => {
        console.error('Error adding new section:', error);
        alert('Failed to add new section. Please try again.');
      });
  } catch (error) {
    console.error('Error adding new section:', error);
    alert('Failed to add new section. Please try again.');
  }
}

function cancelForm() {
  isFormOpen.value = false;
}

// Clear resume function
async function clearResume() {
  if (!confirm('Are you sure you want to clear all resume data? This action cannot be undone.')) {
    return;
  }

  try {
    const response = await fetch('/api/v1/resume', {
      method: 'DELETE'
    });

    if (!response.ok) {
      throw new Error(`Failed to clear resume: ${response.status}`);
    }

    console.log('Resume cleared successfully');
    
    // Reload the resume data to reflect the cleared state
    await loadResumeData();
    
  } catch (error) {
    console.error('Error clearing resume:', error);
    alert('Failed to clear resume. Please try again.');
  }
}

// Function to handle section deletion
function handleSectionDelete(sectionId) {
  // Remove the deleted section from the sections array
  sections.value = sections.value.filter(section => section.id !== sectionId);
  console.log(`Section with ID ${sectionId} removed from UI`);
}


</script>

<template>
  <div class="app-container">
    <div class="left-panel">
      <!-- Header with actions -->
      <div class="panel-header">
        <h2>Resume Builder</h2>
        <button 
          @click="clearResume" 
          class="clear-button"
          title="Clear all resume data"
        >
          Clear Resume
        </button>
      </div>
      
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
        <!-- Section debug info (uncomment for debugging) -->
        <div v-if="false" class="section-debug">
          <p>Total sections: {{ sections.length }}</p>
          <ul>
            <li v-for="section in sections" :key="section.id">
              {{ section.name }} ({{ section.sectionType }}) - ID: {{ section.id || 'MISSING' }}
            </li>
          </ul>
        </div>

        <div v-for="section in sections" :key="section.id" class="section-wrapper">
          <!-- Standard BaseSection for all section types -->
          <BaseSection
            :name="section.name"
            :sectionType="section.sectionType"
            :elements="section.elements"
            :inUse="section.inUse"
            :id="section.id"
            @delete="handleSectionDelete"
            @update:elements="updatedElements => section.elements = updatedElements"
          />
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
    
    <div class="right-panel">
      <div class="preview-header">
        <h2>Live Preview</h2>
        <p>Jake's Resume Template</p>
      </div>
      <ResumePreview 
        :personalDetails="personalDetails" 
        :educationItems="educationItems" 
        :sections="sections" 
      />
    </div>
  </div>
</template>

<style scoped>
/*
|----------------------------------------------------------
| GENERAL STYLES (MONOCHROMATIC/CLEAN UI)
|----------------------------------------------------------
*/
.app-container {
  display: flex;
  min-height: 100vh;
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  gap: 20px;
  padding: 20px;
  background-color: #f5f5f5;
}

.left-panel {
  flex: 1;
  max-width: 600px;
  background-color: #ffffff;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
  padding: 30px;
  height: max-content;
}

.right-panel {
  flex: 1;
  max-width: 650px;
  background-color: #ffffff;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
  padding: 20px;
  position: sticky;
  top: 20px;
  height: max-content;
  max-height: calc(100vh - 40px);
  overflow-y: auto;
}

.preview-header {
  text-align: center;
  margin-bottom: 20px;
  border-bottom: 1px solid #e9ecef;
  padding-bottom: 15px;
}

.preview-header h2 {
  margin: 0;
  color: #343a40;
  font-size: 1.5em;
}

.preview-header p {
  margin: 5px 0 0 0;
  color: #6c757d;
  font-size: 0.9em;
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

/* Panel Header Styles */
.panel-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1rem;
  border-bottom: 1px solid #e0e0e0;
  margin-bottom: 1rem;
}

.panel-header h2 {
  margin: 0;
  color: #333;
  font-size: 1.25rem;
  font-weight: 600;
}

.clear-button {
  background-color: #dc3545;
  color: white;
  border: none;
  padding: 0.5rem 1rem;
  border-radius: 4px;
  cursor: pointer;
  font-size: 0.875rem;
  transition: background-color 0.2s ease;
}

.clear-button:hover {
  background-color: #c82333;
}

.clear-button:active {
  background-color: #bd2130;
}

/*
|----------------------------------------------------------
| RESPONSIVE DESIGN
|----------------------------------------------------------
*/
@media (max-width: 1200px) {
  .app-container {
    flex-direction: column;
  }
  
  .right-panel {
    position: static;
    max-height: none;
    height: auto;
  }
}

@media (max-width: 768px) {
}
</style>
