<script setup>
import { ref } from 'vue';
// Ensure the path is correct in your project for BaseSection
import BaseSection from './components/BaseSection.vue';

// State to manage the list of sections
const sections = ref([]);

// State to manage the form visibility and input
const isFormOpen = ref(false);
const newSectionName = ref(''); // Only collecting the name

// --- Logic ---

// 1. Function to open the input form
function openForm() {
    newSectionName.value = ''; // Clear input on open
    isFormOpen.value = true;
}

// 2. Function to submit the name and add the section
function addSection() {
    const name = newSectionName.value.trim();

    if (!name) {
        alert("Please enter a section name.");
        return;
    }

    // Pushes the new object to the array, defining the name prop
    sections.value.push({
        id: Date.now(),
        name: name
    });

    // Reset state
    isFormOpen.value = false;
    console.log(`Added new section: ${name}`);
}

// 3. Function to cancel the form
function cancelForm() {
    isFormOpen.value = false;
}
</script>

<template>
  <div class="page-container">

    <div class="sections-list-wrapper">
      <template v-if="sections.length === 0">
        <p v-if="!isFormOpen" class="placeholder-message">
          Click the button below to start creating your resume sections.
        </p>
      </template>
      <div v-else class="section-items">
        <div v-for="section in sections" :key="section.id" class="section-wrapper">
          <BaseSection :name="section.name" />
        </div>
      </div>
    </div>

    <div v-if="isFormOpen" class="input-form-container">
      <h3 class="form-title">Define New Section</h3>

      <div class="input-group">
        <label for="section-name-input">Section Name:</label>
        <input
          id="section-name-input"
          type="text"
          v-model="newSectionName"
          @keyup.enter="addSection"
          placeholder="e.g., Education, Projects, Skills"
          class="form-input"
        />
      </div>

      <div class="form-actions">
        <button class="btn btn-cancel" @click="cancelForm">Cancel</button>
        <button class="btn btn-submit" @click="addSection">Add Section</button>
      </div>
    </div>

    <div v-else class="bottom-action-bar">
      <button class="add-button" @click="openForm">
        <span class="icon">+</span> Define New Section
      </button>
    </div>
  </div>
</template>

<style scoped>
/* GENERAL STYLES */
.page-container {
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  max-width: 800px;
  margin: 40px auto;
  padding: 30px;
  background-color: #ffffff; /* Clean white background */
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08); /* Soft shadow */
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

.divider {
    border: 0;
    height: 1px;
    background-color: #e9ecef;
    margin: 30px 0;
}

.placeholder-message {
    padding: 30px;
    text-align: center;
    color: #6c757d;
    background-color: #fff;
    border-radius: 8px;
    border: 1px dashed #ced4da;
}

/* SECTION LIST STYLES */
.section-items {
    display: flex;
    flex-direction: column;
    gap: 20px;
    margin-bottom: 20px;
}

/* BOTTOM BUTTON STYLES */
.bottom-action-bar {
  display: flex;
  justify-content: flex-start;
  padding-top: 15px;
}

.add-button {
  background-color: #ffffff; /* White background */
  color: #343a40; /* Dark text */
  border: 1px solid #ced4da; /* Light gray border */
  border-radius: 6px;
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

/* FORM STYLES */
.input-form-container {
  border: 1px solid #ced4da;
  border-radius: 8px;
  padding: 25px;
  margin-bottom: 20px;
  background-color: #f8f9fa; /* Off-white form background */
}

.form-title {
  font-size: 1.2em;
  color: #343a40;
  border-bottom: 1px solid #e9ecef;
  padding-bottom: 10px;
  margin-top: 0;
  margin-bottom: 20px;
}

.input-group {
  margin-bottom: 15px;
}

label {
  display: block;
  font-size: 0.9em;
  font-weight: 600;
  color: #495057;
  margin-bottom: 5px;
}

.form-input {
  width: 100%;
  padding: 10px;
  border: 1px solid #ced4da;
  border-radius: 5px;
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
  border-radius: 6px;
  font-weight: 500;
  cursor: pointer;
}

.btn-cancel {
  background-color: #f8f9fa;
  color: #6c757d;
  border: 1px solid #ced4da;
}

.btn-submit {
  background-color: #343a40; /* Dark gray submit button */
  color: white;
  border: none;
}

.btn-submit:hover {
  background-color: #495057;
}
</style>
