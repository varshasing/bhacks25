<script setup>
import { ref } from 'vue';
import BaseSection from './components/BaseSection.vue';
// NOTE: Ensure ListElement is imported/available if needed by BaseSection

// State Management
const sections = ref([]);
const isFormOpen = ref(false); // State for showing the input form

// FORM STATE: Now collecting both name and type
const newSection = ref({
  name: '',
  type: 'list', // Default used if user skips selection
});

// Options for the Dropdown Selector (Must match the expected BaseSection 'contentType' prop)
const sectionOptions = [
  { type: 'ListElement', label: 'Simple List/Skills' },
  { type: 'ExperienceElement', label: 'Work/Project Experience' },
];

// --- Logic ---

// 1. Function to open the input form and pre-fill the component type
function openForm(type) {
  // Reset name and set the type based on the menu click
  newSection.value = { name: '', type: type };

  // Close the menu (CSS hover handles visibility, but this ensures state integrity)
  // isMenuOpen.value = false; // Not needed if using CSS hover
  isFormOpen.value = true; // Open the input form
}

// 2. Function to submit the name and add the section
function addSection() {
  const name = newSection.value.name.trim();
  const type = newSection.value.type;

  if (!name || !type) {
    alert("Please enter a section name and select a section type.");
    return;
  }

  sections.value.push({
    id: Date.now(),
    name: name,
    contentType: type // Passes the selected type to BaseSection
  });

  isFormOpen.value = false;
  console.log(`Added new section: ${name} (Type: ${type})`);
}

function cancelForm() {
  isFormOpen.value = false;
}
</script>

<template>
  <div class="page-container">

    <header>
      <h1>Resume Section Creator</h1>
    </header>
    <div class="sections-list-wrapper">
      <template v-if="sections.length === 0">
        <p v-if="!isFormOpen" class="placeholder-message">
          Click the button below to start creating your resume sections.
        </p>
      </template>
      <div v-else class="section-items">
        <div v-for="section in sections" :key="section.id" class="section-wrapper">
          <BaseSection :name="section.name" :sectionType="section.contentType" />
        </div>
      </div>
    </div>

    <div v-if="isFormOpen" class="input-form-container">
      <h3 class="form-title">Define New Section</h3>

      <div class="input-group">
        <label for="section-type-display">Section Type:</label>
        <input type="text" :value="sectionOptions.find(opt => opt.type === newSection.type)?.label" class="form-input"
          disabled>
      </div>

      <div class="input-group">
        <label for="section-name-input">Section Name:</label>
        <input id="section-name-input" type="text" v-model="newSection.name" @keyup.enter="addSection"
          placeholder="e.g., Education, Projects, Skills" class="form-input" />
      </div>

      <div class="form-actions">
        <button class="btn btn-cancel" @click="cancelForm">Cancel</button>
        <button class="btn btn-submit" @click="addSection">Add Section</button>
      </div>
    </div>

    <div v-else class="bottom-action-bar">
      <div class="add-menu-container">
        <button class="add-button">
          <span class="icon">+</span> Define New Section
        </button>

        <div class="dropdown-menu">
          <div class="dropdown-title">Choose Section Type:</div>
          <div v-for="option in sectionOptions" :key="option.type" class="dropdown-item" @click="openForm(option.type)">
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

header {
  border-bottom: 2px solid #e9ecef;
  margin-bottom: 30px;
  padding-bottom: 15px;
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
  color: #343a40;
  border: 1px solid #ced4da;
  border-radius: 4px;
  padding: 10px 25px;
  font-size: 1em;
  font-weight: 500;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 8px;
  transition: background-color 0.2s, border-color 0.2s;
}

.add-button:hover {
  background-color: #f8f9fa;
  border-color: #adb5bd;
}

.add-menu-container {
  position: relative;
  /* CRUCIAL: Establishes context for the absolute dropdown */
}

.dropdown-menu {
  position: absolute;
  top: 100%;
  /* Places the menu directly below the button */
  left: 0;
  z-index: 20;
  min-width: 280px;
  background: #ffffff;
  border: 1px solid #ced4da;
  border-radius: 4px;
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
  margin-top: 5px;
  /* Small gap between button and menu */
  overflow: hidden;

  /* HIDDEN BY DEFAULT (for the hover effect) */
  visibility: hidden;
  opacity: 0;
  transform: translateY(-5px);
  transition: opacity 0.2s, visibility 0.2s, transform 0.2s;
}

/* 💡 SHOW ON HOVER 💡 */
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
