<template>
  <div class="education-section">
    <BaseSection :name="sectionName" :elements="modelValue" :allowAdd="true" :addButtonText="`Add ${itemName}`"
      @add="addEducation">
      <template #element="{ element, index }">
        <div class="education-item-card">
          <form v-if="element.isEditing" @submit.prevent="handleSubmit(element)" class="input-form-container">
            <h3 class="form-title">Edit {{ itemName }}</h3>

            <!-- Required Fields -->
            <div class="input-group">
              <label>School or Institution Name <span class="required">*</span></label>
              <input type="text" v-model="element.school" placeholder="e.g., Boston University" class="form-input"
                required />
            </div>

            <div class="input-group">
              <label>Degree <span class="required">*</span></label>
              <input type="text" v-model="element.degree" placeholder="e.g., B.S. in Computer Science"
                class="form-input" required />
            </div>

            <div class="input-row three-cols">
              <div class="input-group">
                <label>GPA</label>
                <input type="text" v-model="element.gpa" placeholder="e.g., 3.8/4.0" class="form-input" />
              </div>
              <div class="input-group">
                <label>Location <span class="required">*</span></label>
                <input type="text" v-model="element.location" placeholder="e.g., Boston, MA" class="form-input"
                  required />
              </div>
              <div class="grid-spacer"></div>
            </div>

            <div class="input-row three-cols">
              <div class="input-group">
                <label>Start Date <span class="required">*</span></label>
                <input type="text" v-model="element.startDate" placeholder="e.g., 2015" class="form-input" required />
              </div>
              <div class="input-group">
                <label>End Date <span class="required">*</span></label>
                <input type="text" v-model="element.endDate" placeholder="e.g., 2019" class="form-input"
                  :disabled="element.currentlyStudying" required />
              </div>
              <div class="input-group checkbox-group">
                <label class="checkbox-label">
                  <input type="checkbox" v-model="element.currentlyStudying">
                  Currently Studying
                </label>
              </div>
            </div>

            <!-- Optional Field -->
            <div class="input-group">
              <label>Relevant Classes</label>
              <textarea v-model="element.classes"
                placeholder="e.g., Data Structures, Algorithms, Web Development, Machine Learning"
                class="form-input text-area" rows="3"></textarea>
              <small class="form-text text-muted">List your relevant courses, separated by commas</small>
            </div>

            <div class="form-actions">
              <button type="button" class="btn btn-cancel" @click="cancelEdit(element, index)">Cancel</button>
              <button type="submit" class="btn btn-submit">Save & Display</button>
            </div>
          </form>

          <div v-else>
            <div class="display-header-actions-outside">
              <input type="checkbox" v-model="element.inUse" class="display-checkbox"
                title="Include/Exclude from Resume">
              <button class="action-btn edit-btn" @click="element.isEditing = true">✎</button>
              <button class="action-btn delete-btn-display" @click="handleDelete(element.id, index)"
                title="Delete Item">🗑️</button>
            </div>

            <div class="display-mode-card" :class="{ 'is-not-included': !element.inUse }">
              <div class="display-content">
                <div class="display-header">
                  <h4 class="degree-name">{{ element.degree }}</h4>
                  <span class="dates">{{ element.startDate }} - {{ element.currentlyStudying ? 'Present' :
                    element.endDate }}</span>
                </div>

                <div class="display-meta">
                  <span class="school-name">{{ element.school }}</span>
                  <span v-if="element.location" class="location">{{ element.location }}</span>
                </div>

                <div v-if="element.gpa" class="gpa-info">
                  GPA: {{ element.gpa }}
                </div>

                <div v-if="element.classes" class="classes-info">
                  <div class="classes-label">Relevant Classes:</div>
                  <div class="classes-content">{{ element.classes }}</div>
                </div>
              </div>

              <div v-if="!element.inUse" class="not-included-overlay">EXCLUDED</div>
            </div>
          </div>
        </div>
      </template>
    </BaseSection>
  </div>
</template>

<script setup>
import { defineProps, defineEmits } from 'vue';
import BaseSection from '../BaseSection.vue';

// Define props
const props = defineProps({
  modelValue: {
    type: Array,
    default: () => []
  },
  sectionName: {
    type: String,
    default: 'Education'
  },
  itemName: {
    type: String,
    default: 'Education'
  },
  startInEditMode: {
    type: Boolean,
    default: true
  },
  requireLocation: {
    type: Boolean,
    default: true
  }
});

// Define emits
const emit = defineEmits(['update:modelValue', 'add', 'edit', 'delete']);

// Function to create a new education item
function addEducation() {
  const newItem = {
    id: Date.now().toString(),
    school: '',
    degree: '',
    gpa: '',
    location: '',
    startDate: '',
    endDate: '',
    currentlyStudying: false,
    classes: '',
    inUse: true,
    isEditing: true,
    type: 'Education' // Add type for consistency with API format
  };

  const updatedItems = [...props.modelValue, newItem];
  emit('update:modelValue', updatedItems);
  emit('add', newItem);
}

// Function to handle form submission
function handleSubmit(item) {
  // Validate required fields
  if (!item.school || !item.degree || !item.startDate ||
    (!item.currentlyStudying && !item.endDate) ||
    (props.requireLocation && !item.location)) {

    const missingFields = [];
    if (!item.school) missingFields.push('School');
    if (!item.degree) missingFields.push('Degree');
    if (!item.startDate) missingFields.push('Start Date');
    if (!item.currentlyStudying && !item.endDate) missingFields.push('End Date');
    if (props.requireLocation && !item.location) missingFields.push('Location');

    alert(`Please fill out all required fields: ${missingFields.join(', ')}`);
    return;
  }

  // Create a new copy with isEditing set to false
  const updatedItem = { ...item, isEditing: false };

  // Find and replace the item in the array
  const updatedItems = props.modelValue.map(el =>
    el.id === updatedItem.id ? updatedItem : el
  );

  // Emit the updated array and the edited item
  emit('update:modelValue', updatedItems);
  emit('edit', updatedItem);
}

// Function to cancel editing
function cancelEdit(item, index) {
  // If it's a new item with no meaningful data, delete it
  if (item.school.trim() === '' && item.degree.trim() === '') {
    handleDelete(item.id, index);
    return;
  }

  // Otherwise just turn off editing mode
  const updatedItems = [...props.modelValue];
  updatedItems[index] = { ...updatedItems[index], isEditing: false };
  emit('update:modelValue', updatedItems);
}

// Function to delete an education item
function handleDelete(id, index) {
  if (confirm('Are you sure you want to delete this education item?')) {
    const updatedItems = props.modelValue.filter((_, i) => i !== index);
    emit('update:modelValue', updatedItems);
    emit('delete', id);
  }
}
</script>

<style scoped>
/* Since we're using BaseSection, we only need styling specific to the education elements */
.education-section {
  margin-top: 20px;
  margin-bottom: 20px;
}

.education-item-card {
  padding: 15px;
  position: relative;
  margin-bottom: 20px;
}

.input-form-container {
  padding: 20px;
  background-color: #f8fcff;
  margin: -15px;
  margin-top: 0px;
  margin-bottom: 20px;
  /* Adding bottom margin to edit mode form */
  border: 1px solid #cceeff;
  border-radius: 6px;
}

.form-title {
  font-size: 1.2em;
  color: rgb(22, 22, 22);
  border-bottom: 1px solid #cceeff;
  padding-bottom: 10px;
  margin-top: 0;
  margin-bottom: 15px;
}

.required {
  color: #dc3545;
  font-weight: bold;
}

.input-group {
  margin-bottom: 15px;
}

label {
  display: block;
  font-size: 0.9em;
  font-weight: 500;
  color: #555;
  margin-bottom: 5px;
}

.form-input {
  width: 100%;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 4px;
  box-sizing: border-box;
  font-size: 0.9em;
  transition: border-color 0.2s;
  background-color: #fff;
}

.form-input:focus {
  border-color: #4A90E2;
  outline: none;
  box-shadow: 0 0 0 2px rgba(74, 144, 226, 0.2);
}

.form-input:disabled {
  background-color: #f5f5f5;
  cursor: not-allowed;
}

.input-row {
  display: grid;
  gap: 10px;
  margin-bottom: 10px;
}

.three-cols {
  grid-template-columns: 1fr 1fr 1fr;
  align-items: end;
}

.grid-spacer {
  min-height: 10px;
}

.checkbox-group {
  display: flex;
  align-items: flex-end;
  padding-bottom: 10px;
}

.checkbox-label {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 0.9em;
  color: #343a40;
  cursor: pointer;
}

.checkbox-label input[type="checkbox"] {
  transform: scale(1.1);
  cursor: pointer;
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  margin-top: 20px;
}

.btn {
  padding: 8px 15px;
  border-radius: 5px;
  cursor: pointer;
  font-size: 0.9em;
  transition: background-color 0.2s;
}

.btn-cancel {
  background-color: #eee;
  color: #555;
  border: 1px solid #ccc;
}

.btn-cancel:hover {
  background-color: #ddd;
}

.btn-submit {
  background-color: #4A90E2;
  color: white;
  border: none;
}

.btn-submit:hover {
  background-color: #357ABD;

}

.display-header-actions-outside {
  position: absolute;
  right: -10px;
  z-index: 10;
  display: flex;
  flex-direction: column;
  gap: 8px;
  align-items: center;
  top: 50%;
  transform: translateY(-50%);
}

.display-checkbox {
  transform: scale(1.2);
  cursor: pointer;
}

.action-btn {
  background: none;
  border: none;
  color: #6c757d;
  cursor: pointer;
  font-size: 0.9em;
  transition: color 0.15s;
  padding: 2px;
}

.edit-btn:hover {
  color: #007bff;
}

.delete-btn-display:hover {
  color: #dc3545;
}

.display-mode-card {
  border: 1px solid #ced4da;
  border-radius: 6px;
  padding: 15px;
  background-color: #ffffff;
  position: relative;
  box-shadow: 0 1px 4px rgba(0, 0, 0, 0.05);
  padding-right: 15px;
  margin-bottom: 20px;
  /* Adding bottom margin to display mode */
}

.is-not-included {
  opacity: 0.6;
}

.not-included-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(255, 255, 255, 0.7);
  color: #dc3545;
  font-size: 1.2em;
  font-weight: bold;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 6px;
  pointer-events: none;
  opacity: 0.9;
}

.display-content {
  padding-top: 5px;
}

.display-header {
  display: flex;
  justify-content: space-between;
  margin-bottom: 2px;
}

.school-name {
  font-size: 1.1em;
  font-weight: 600;
  color: #343a40;
  margin: 0;
}

.dates {
  font-size: 0.9em;
  font-weight: 400;
  color: #495057;
  white-space: nowrap;
}

.display-meta {
  display: flex;
  font-size: 0.95em;
  color: #6c757d;
  margin-bottom: 5px;
  gap: 10px;
}

.degree-name {
  font-size: 1.1em;
  font-weight: 600;
  color: #343a40;
  margin: 0;
}

.location {
  color: #6c757d;
  font-size: 0.9em;
}

.gpa-info {
  font-size: 0.9em;
  color: #495057;
  margin-top: 5px;
}

.text-area {
  resize: vertical;
  min-height: 80px;
}

.form-text {
  display: block;
  margin-top: 5px;
  font-size: 0.8em;
  color: #6c757d;
}

.classes-info {
  margin-top: 10px;
  font-size: 0.9em;
}

.classes-label {
  font-weight: 600;
  color: #495057;
  margin-bottom: 3px;
}

.classes-content {
  color: #6c757d;
  line-height: 1.4;
}
</style>
