<template>
  <div class="education-section" :data-education-section-id="props.sectionId">
    <!-- Debug info panel (hidden in production) -->
    <div v-if="false" class="debug-panel">
      <div><strong>Section ID:</strong> {{ props.sectionId || 'MISSING' }}</div>
      <div><strong>Items count:</strong> {{ localEducationItems.length }}</div>
      <div v-if="debugInfo.lastError"><strong>Last error:</strong> {{ JSON.stringify(debugInfo.lastError) }}</div>
      <button @click="verifySectionId" class="debug-btn">Verify ID</button>
    </div>

    <BaseSection
      :name="sectionName"
      :elements="localEducationItems"
      :allowAdd="true"
      :addButtonText="`Add ${itemName}`"
      :id="sectionId"
      @add="addEducation"
    >
      <template #element="{ element, index }">
        <div class="education-item-card">
          <form v-if="element.isEditing" @submit.prevent="handleSubmit(element)" class="input-form-container">
            <h3 class="form-title">Edit {{ itemName }}</h3>

            <!-- Required Fields -->
            <div class="input-group">
              <label>School or Institution Name <span class="required">*</span></label>
              <input type="text" 
                :value="element.school" 
                @input="updateEducationField(element, 'school', $event.target.value)"
                placeholder="e.g., Boston University" 
                class="form-input"
                required />
            </div>

            <div class="input-group">
              <label>Degree <span class="required">*</span></label>
              <input type="text" 
                :value="element.degree"
                @input="updateEducationField(element, 'degree', $event.target.value)"
                placeholder="e.g., B.S. in Computer Science"
                class="form-input" required />
            </div>

            <div class="input-row three-cols">
              <div class="input-group">
                <label>GPA</label>
                <input type="text" 
                  :value="element.gpa"
                  @input="updateEducationField(element, 'gpa', $event.target.value)"
                  placeholder="e.g., 3.8/4.0" 
                  class="form-input" />
              </div>
              <div class="input-group">
                <label>Location <span class="required">*</span></label>
                <input type="text" 
                  :value="element.location"
                  @input="updateEducationField(element, 'location', $event.target.value)"
                  placeholder="e.g., Boston, MA" 
                  class="form-input"
                  required />
              </div>
              <div class="grid-spacer"></div>
            </div>

            <div class="input-row three-cols">
              <div class="input-group">
                <label>Start Date <span class="required">*</span></label>
                <input type="text" 
                  :value="element.startDate"
                  @input="updateEducationField(element, 'startDate', $event.target.value)"
                  placeholder="e.g., 2015" 
                  class="form-input" required />
              </div>
              <div class="input-group">
                <label>End Date <span class="required">*</span></label>
                <input type="text" 
                  :value="element.endDate"
                  @input="updateEducationField(element, 'endDate', $event.target.value)"
                  placeholder="e.g., 2019" 
                  class="form-input"
                  :disabled="element.currentlyStudying" required />
              </div>
              <div class="input-group checkbox-group">
                <label class="checkbox-label">
                  <input type="checkbox" 
                    :checked="element.currentlyStudying"
                    @change="updateEducationField(element, 'currentlyStudying', $event.target.checked)">
                  Currently Studying
                </label>
              </div>
            </div>

            <!-- Optional Field -->
            <div class="input-group">
              <label>Relevant Classes</label>
              <textarea 
                :value="element.classes"
                @input="updateEducationField(element, 'classes', $event.target.value)"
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
import { defineProps, defineEmits, watch, ref, onMounted } from 'vue';
import BaseSection from '../BaseSection.vue';
import axios from 'axios';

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
  sectionId: {
    type: String,
    required: true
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

// Function to handle real-time updates for live preview
function updateEducationField(element, field, value) {
  element[field] = value;
  // Create a new array to trigger reactivity
  const updatedItems = [...props.modelValue];
  emit('update:modelValue', updatedItems);
}

// Local copy of education items
const localEducationItems = ref([]);

// Debug info with improved error capturing
const debugInfo = ref({
  sectionIdFromProps: props.sectionId,
  componentMounted: false,
  lastError: null,
  apiResponses: []
});

// Initialize local items from props
watch(() => props.modelValue, (newValue) => {
  console.log('[EducationInfo] modelValue changed:', newValue);
  localEducationItems.value = [...newValue];
}, { immediate: true, deep: true });

// Function to create a new education item - with improved error handling
async function addEducation() {
  try {
    const sectionId = props.sectionId;
    console.log(`[EducationInfo] Creating education element in section: ${sectionId}`);

    // Validate section ID more rigorously
    if (!sectionId || sectionId === 'undefined' || sectionId === 'null') {
      const errorMsg = `Cannot create education element: Invalid Section ID (${sectionId})`;
      console.error(errorMsg);
      debugInfo.value.lastError = errorMsg;

      // Show error with more details
      alert(`Error: Cannot create education element because the section ID is invalid (${sectionId}).`);
      return;
    }

    // Create the API data
    const apiData = {
      type: 'Education',
      school: '',
      degree: '',
      location: '',
      start_date: '',
      end_date: '',
      gpa: '',
      classes: '',
      inUse: true
    };

    // Log API request details
    console.log(`[EducationInfo] API Request URL: /api/v1/section/${sectionId}/element`);
    console.log('[EducationInfo] Request payload:', JSON.stringify(apiData, null, 2));

    let response;
    try {
      response = await axios.post(`/api/v1/section/${sectionId}/element`, apiData);

      // Store API response for debugging
      debugInfo.value.apiResponses.push({
        type: 'POST success',
        timestamp: new Date().toISOString(),
        data: response.data
      });

      console.log('[EducationInfo] API Response:', response.data);
    } catch (apiError) {
      // Enhanced API error handling with full details
      const errorDetail = {
        message: apiError.message,
        status: apiError.response?.status,
        statusText: apiError.response?.statusText,
        data: apiError.response?.data,
        url: apiError.config?.url
      };

      console.error('[EducationInfo] API error creating education element:', errorDetail);
      debugInfo.value.lastError = errorDetail;

      // Show more helpful error message
      alert(`Failed to create education element: ${apiError.message}. Check the console for details.`);
      return;
    }

    const newElementFromApi = response.data;

    // Additional validation for API response
    if (!newElementFromApi || !newElementFromApi.id) {
      console.error('[EducationInfo] API response missing element data or ID:', newElementFromApi);
      alert('Error: API response missing element data. Check the console for details.');
      return;
    }

    // Format the API response to match our component format
    const formattedItem = {
      id: newElementFromApi.id,
      school: newElementFromApi.school || '',
      degree: newElementFromApi.degree || '',
      gpa: newElementFromApi.gpa || '',
      location: newElementFromApi.location || '',
      startDate: newElementFromApi.start_date || '',
      endDate: newElementFromApi.end_date || '',
      currentlyStudying: false,
      classes: newElementFromApi.classes || '',
      inUse: true,
      isEditing: true,
      type: 'Education',
      sectionId: sectionId  // Store the section ID with the element
    };

    // Add to local items
    const updatedItems = [...localEducationItems.value, formattedItem];
    localEducationItems.value = updatedItems;

    // Emit update
    emit('update:modelValue', updatedItems);
    emit('add', formattedItem);

    console.log('[EducationInfo] Added education item:', formattedItem);
    console.log('[EducationInfo] Updated education items:', updatedItems);

  } catch (error) {
    console.error('[EducationInfo] Fatal error creating education element:', error);
    debugInfo.value.lastError = error.toString();
    alert('Failed to create education element due to an unexpected error. Check the console for details.');
  }
}

// Function to handle form submission
async function handleSubmit(item) {
  // Validation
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

  try {
    // Set end date based on currentlyStudying
    const endDate = item.currentlyStudying ? 'Present' : item.endDate;

    // Create API-ready data
    const apiData = {
      id: item.id,
      type: 'Education',
      school: item.school,
      degree: item.degree,
      location: item.location,
      start_date: item.startDate,
      end_date: endDate,
      gpa: item.gpa || '',
      classes: item.classes || '',
      inUse: item.inUse
    };

    // Make API call
    if (props.sectionId && item.id) {
      try {
        console.log(`API Request: PUT /api/v1/section/${props.sectionId}/element/${item.id}`);
        console.log('Request data:', apiData);

        const response = await axios.put(
          `/api/v1/section/${props.sectionId}/element/${item.id}`,
          apiData
        );

        console.log('API Response:', response.data);
      } catch (apiError) {
        console.error('API error updating education element:', apiError);
        throw apiError;
      }
    }

    // Create updated item (turn off editing mode)
    const updatedItem = {
      ...item,
      isEditing: false,
      endDate: endDate
    };

    // Update local items
    const updatedItems = localEducationItems.value.map(el =>
      el.id === updatedItem.id ? updatedItem : el
    );

    localEducationItems.value = updatedItems;

    // Emit update
    emit('update:modelValue', updatedItems);
    emit('edit', updatedItem);

    console.log('Saved education item:', updatedItem);
    console.log('Updated education items:', updatedItems);

  } catch (error) {
    console.error('Error saving education element:', error);
    alert('Failed to save education element. Please try again.');
  }
}

// Function to cancel editing
function cancelEdit(item, index) {
  // If it's a new item with no meaningful data, delete it
  if (item.school.trim() === '' && item.degree.trim() === '') {
    handleDelete(item.id, index);
    return;
  }

  // Otherwise just turn off editing mode
  const updatedItems = [...localEducationItems.value];
  updatedItems[index] = { ...updatedItems[index], isEditing: false };
  localEducationItems.value = updatedItems;
  emit('update:modelValue', updatedItems);
}

// Function to delete an education item
async function handleDelete(id, index) {
  if (!confirm('Are you sure you want to delete this education item?')) {
    return;
  }

  try {
    // Make API call
    if (props.sectionId && id) {
      try {
        console.log(`API Request: DELETE /api/v1/section/${props.sectionId}/element/${id}`);
        await axios.delete(`/api/v1/section/${props.sectionId}/element/${id}`);
        console.log('Education element deleted via API');
      } catch (apiError) {
        console.error('API error deleting education element:', apiError);
        // Continue with local deletion even if API fails
      }
    }

    // Update local items
    const updatedItems = localEducationItems.value.filter((_, i) => i !== index);
    localEducationItems.value = updatedItems;

    // Emit update
    emit('update:modelValue', updatedItems);
    emit('delete', id);

    console.log(`Deleted education item: ${id}`);
    console.log('Updated education items:', updatedItems);

  } catch (error) {
    console.error('Error deleting education element:', error);
    alert('Failed to delete education element. Please try again.');
  }
}

// Enhanced section ID verification on mount
onMounted(() => {
  debugInfo.value.componentMounted = true;
  console.log(`[EducationInfo] Component mounted with sectionId: ${props.sectionId}`);

  // Additional validation for the section ID
  if (!props.sectionId) {
    console.error('[EducationInfo] ERROR: No sectionId provided to EducationInfo component');
    debugInfo.value.lastError = 'No section ID provided';
  } else if (props.sectionId === 'undefined' || props.sectionId === 'null') {
    console.error(`[EducationInfo] ERROR: Invalid sectionId provided: ${props.sectionId}`);
    debugInfo.value.lastError = `Invalid section ID: ${props.sectionId}`;
  }
});

// Add a function to verify section ID
function verifySectionId() {
  const sectionId = props.sectionId;
  console.log(`[EducationInfo] Verifying section ID: ${sectionId}`);

  if (!sectionId) {
    return { valid: false, reason: 'Section ID is missing' };
  }

  return { valid: true, id: sectionId };
}

// Debugging function to log modelValue changes
function logItems() {
  console.log('Current education items:', localEducationItems.value);
  console.log('modelValue prop:', props.modelValue);
}

// Call initially and whenever items change
watch(localEducationItems, logItems, { immediate: true, deep: true });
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

/* Debug panel styling */
.debug-panel {
  border: 1px solid #f8d7da;
  background-color: #fff3f3;
  padding: 10px;
  margin-bottom: 10px;
  border-radius: 4px;
  font-size: 12px;
  color: #721c24;
  font-family: monospace;
  white-space: pre-wrap;
  word-break: break-all;
}

.debug-btn {
  background-color: #6c757d;
  color: white;
  border: none;
  border-radius: 3px;
  padding: 2px 5px;
  margin-top: 5px;
  font-size: 10px;
  cursor: pointer;
}
</style>
