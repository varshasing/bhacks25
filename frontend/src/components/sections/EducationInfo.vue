<template>
  <div class="education-item-card">

    <form v-if="isEditing" @submit.prevent="saveEducation" class="input-form-container">

      <h3 class="form-title">Edit Education Element</h3>

      <div class="top-actions-row">
        <label class="checkbox-label">
          <input type="checkbox" v-model="editData.inUse">
          Include in resume
        </label>
        <button type="button" class="delete-btn" @click="deleteEducation" title="Delete Item">
          <span class="icon">🗑️</span>
        </button>
      </div>

      <div class="input-group">
        <label>School/Institution <span class="required">*</span></label>
        <input
          :value="editData.school"
          @input="updateEducationField('school', $event.target.value)"
          type="text"
          class="form-input"
          placeholder="University or Institution name"
          required
        >
      </div>

      <div class="input-group">
        <label>Degree <span class="required">*</span></label>
        <input
          :value="editData.degree"
          @input="updateEducationField('degree', $event.target.value)"
          type="text"
          class="form-input"
          placeholder="Bachelor of Science in Computer Science"
          required
        >
      </div>

      <div class="input-row three-cols">
        <div class="input-group">
          <label>Location</label>
          <input
            :value="editData.location"
            @input="updateEducationField('location', $event.target.value)"
            type="text"
            class="form-input"
            placeholder="City, State"
          >
        </div>
        <div class="input-group">
          <label>Start Date</label>
          <input
            :value="editData.startDate"
            @input="updateEducationField('startDate', $event.target.value)"
            type="text"
            class="form-input"
            placeholder="e.g., Aug 2020"
          >
        </div>
        <div class="input-group">
          <label>End Date</label>
          <input
            :value="editData.endDate"
            @input="updateEducationField('endDate', $event.target.value)"
            type="text"
            class="form-input"
            placeholder="e.g., May 2024"
            :disabled="editData.currentlyStudying"
          >
        </div>
      </div>

      <div class="input-group">
        <label class="checkbox-label">
          <input
            type="checkbox"
            :checked="editData.currentlyStudying"
            @change="handleCurrentlyStudyingChange($event.target.checked)"
          >
          Currently studying here
        </label>
      </div>

      <div class="input-row two-cols">
        <div class="input-group">
          <label>GPA</label>
          <input
            :value="editData.gpa"
            @input="updateEducationField('gpa', $event.target.value)"
            type="text"
            class="form-input"
            placeholder="3.85"
          >
        </div>
        <div class="grid-spacer"></div>
      </div>

      <div class="input-group">
        <label>Relevant Coursework</label>
        <textarea
          :value="editData.classes"
          @input="updateEducationField('classes', $event.target.value)"
          class="form-textarea"
          rows="3"
          placeholder="Data Structures, Algorithms, Software Engineering..."
        ></textarea>
      </div>

      <div class="form-actions">
        <button type="button" class="btn btn-cancel" @click="cancelEdit" :disabled="isUpdating">
          Cancel
        </button>
        <button type="submit" class="btn btn-submit" :disabled="isUpdating">
          {{ isUpdating ? 'Saving...' : 'Save & Display' }}
        </button>
      </div>

    </form>

    <div v-else>
      <div class="display-header-actions-outside">
        <input
          type="checkbox"
          :checked="editData.inUse"
          @change="toggleInUse"
          class="display-checkbox"
          title="Include/Exclude from Resume"
        >
        <button class="action-btn edit-btn" @click="startEdit">✎</button>
        <button class="action-btn delete-btn-display" @click="deleteEducation" title="Delete Education">🗑️</button>
      </div>

      <div class="display-mode-card" :class="{ 'is-not-included': !editData.inUse }">
        <div class="display-content">
          <div class="display-header">
            <h4 class="school-name">{{ props.school || editData.school || 'School Name' }}</h4>
            <span class="dates">{{ props.startDate || editData.startDate || 'Start' }} – {{ props.currentlyStudying ? 'Present' : (props.endDate || editData.endDate || 'End') }}</span>
          </div>

          <div class="display-meta">
            <span class="degree-name">{{ props.degree || editData.degree || 'Degree' }}</span>
            <span v-if="props.location || editData.location" class="location">({{ props.location || editData.location }})</span>
          </div>

          <div v-if="props.gpa || editData.gpa" class="gpa-display">GPA: {{ props.gpa || editData.gpa }}</div>

          <div v-if="props.classes || editData.classes" class="classes-display">
            <strong>Relevant Coursework:</strong> {{ props.classes || editData.classes }}
          </div>

          <p v-if="!props.school && !props.degree && !editData.school && !editData.degree" class="no-content-message">
            No education details added. Click ✎ to edit.
          </p>
        </div>

        <div v-if="!editData.inUse" class="not-included-overlay">EXCLUDED</div>
      </div>
    </div>

  </div>
</template>

<script setup>
import { ref, reactive, onMounted, watch } from 'vue';
import axios from 'axios';

const props = defineProps({
  id: { required: true },
  sectionId: { type: String, required: true },
  school: { type: String, default: '' },
  degree: { type: String, default: '' },
  location: { type: String, default: '' },
  startDate: { type: String, default: '' },
  endDate: { type: String, default: '' },
  currentlyStudying: { type: Boolean, default: false },
  gpa: { type: String, default: '' },
  classes: { type: String, default: '' },
  inUse: { type: Boolean, default: true },
  isEditing: { type: Boolean, default: false }
});

const emit = defineEmits(['dataSubmit', 'deleteItem']);

const isEditing = ref(props.isEditing);
const isUpdating = ref(false);
const editData = reactive({});

// Function to handle real-time updates for live preview
function updateEducationField(field, value) {
  editData[field] = value;

  // Emit the updated data immediately for live preview
  const updatedData = {
    id: props.id,
    sectionId: props.sectionId,
    school: editData.school,
    degree: editData.degree,
    location: editData.location,
    startDate: editData.startDate,
    endDate: editData.endDate,
    currentlyStudying: editData.currentlyStudying,
    gpa: editData.gpa,
    classes: editData.classes,
    inUse: editData.inUse,
    isEditing: true, // Keep editing state
    sectionType: 'EducationElement' // IMPORTANT: Use EducationElement for ResumePreview compatibility
  };

  emit('dataSubmit', updatedData);
}

// Handle checkbox change for currently studying
function handleCurrentlyStudyingChange(value) {
  editData.currentlyStudying = value;
  if (value) {
    editData.endDate = '';
  }
  updateEducationField('currentlyStudying', value);
}

// Function to toggle inUse state and update live preview
async function toggleInUse() {
  const newIncludeState = !editData.inUse;

  try {
    // Create API-ready data object with updated inUse state
    const apiData = {
      id: props.id,
      type: 'Education',
      school: editData.school,
      degree: editData.degree,
      location: editData.location,
      start_date: editData.startDate,
      end_date: editData.currentlyStudying ? '' : editData.endDate,
      gpa: editData.gpa,
      classes: editData.classes,
      inUse: newIncludeState
    };

    // Make API call if we have a section ID
    if (props.sectionId) {
      const response = await axios.put(
        `/api/v1/section/${props.sectionId}/element/${props.id}`,
        apiData
      );
      console.log('Education inclusion updated via API:', response.data);
    }

    // Update local state after API success
    editData.inUse = newIncludeState;

    // Create the UI element data object for immediate live preview
    const uiData = {
      id: props.id,
      sectionId: props.sectionId,
      school: editData.school,
      degree: editData.degree,
      location: editData.location,
      startDate: editData.startDate,
      endDate: editData.endDate,
      currentlyStudying: editData.currentlyStudying,
      gpa: editData.gpa,
      classes: editData.classes,
      inUse: newIncludeState,
      isEditing: false,
      sectionType: 'EducationElement' // IMPORTANT: Use EducationElement for ResumePreview compatibility
    };

    // Emit the updated data to parent component for live preview
    emit('dataSubmit', uiData);
  } catch (error) {
    console.error("Error updating education inclusion state:", error);
    alert("Failed to update inclusion state. Please try again.");
  }
}

onMounted(() => {
  resetEditData();
  if (!props.school && !props.degree) {
    isEditing.value = true;
  }
});

function resetEditData() {
  Object.assign(editData, {
    school: props.school || '',
    degree: props.degree || '',
    location: props.location || '',
    startDate: props.startDate || '',
    endDate: props.endDate || '',
    currentlyStudying: props.currentlyStudying || false,
    gpa: props.gpa || '',
    classes: props.classes || '',
    inUse: props.inUse
  });
}

function startEdit() {
  resetEditData();
  isEditing.value = true;
}

function cancelEdit() {
  resetEditData();
  isEditing.value = false;
}

// Watch editData for real-time updates to live preview
watch(() => editData, (newVal) => {
  // Only emit if we're not in edit mode to avoid conflicts
  if (!isEditing.value) {
    const updatedData = {
      id: props.id,
      sectionId: props.sectionId,
      school: newVal.school,
      degree: newVal.degree,
      location: newVal.location,
      startDate: newVal.startDate,
      endDate: newVal.endDate,
      currentlyStudying: newVal.currentlyStudying,
      gpa: newVal.gpa,
      classes: newVal.classes,
      inUse: newVal.inUse,
      isEditing: false,
      sectionType: 'EducationElement' // IMPORTANT: Use EducationElement for ResumePreview compatibility
    };
    emit('dataSubmit', updatedData);
  }
}, { deep: true });

async function saveEducation() {
  if (!editData.school || !editData.degree) {
    alert('School and degree are required');
    return;
  }

  isUpdating.value = true;
  try {
    const apiData = {
      type: 'Education',
      school: editData.school,
      degree: editData.degree,
      location: editData.location,
      start_date: editData.startDate,
      end_date: editData.currentlyStudying ? '' : editData.endDate,
      gpa: editData.gpa,
      classes: editData.classes,
      inUse: editData.inUse
    };

    await axios.put(`/api/v1/section/${props.sectionId}/element/${props.id}`, apiData);

    const finalData = {
      id: props.id,
      sectionId: props.sectionId,
      school: editData.school,
      degree: editData.degree,
      location: editData.location,
      startDate: editData.startDate,
      endDate: editData.endDate,
      currentlyStudying: editData.currentlyStudying,
      gpa: editData.gpa,
      classes: editData.classes,
      inUse: editData.inUse,
      isEditing: false,
      sectionType: 'EducationElement' // IMPORTANT: Use EducationElement for ResumePreview compatibility
    };

    emit('dataSubmit', finalData);
    isEditing.value = false;
    console.log('[EducationInfo] Education saved successfully');
  } catch (error) {
    console.error('Error saving education:', error);
    alert('Failed to save education');
  } finally {
    isUpdating.value = false;
  }
}

async function deleteEducation() {
  if (!confirm('Are you sure you want to delete this education entry?')) {
    return;
  }

  isUpdating.value = true;
  try {
    await axios.delete(`/api/v1/section/${props.sectionId}/element/${props.id}`);
    emit('deleteItem', props.id);
    console.log('[EducationInfo] Education deleted successfully');
  } catch (error) {
    console.error('Error deleting education:', error);
    alert('Failed to delete education');
  } finally {
    isUpdating.value = false;
  }
}
</script>

<style scoped>
/* Base card styles */
.education-item-card {
  padding: 15px;
  position: relative;
}

/* Edit form styles */
.input-form-container {
  padding: 20px;
  background-color: hsl(206, 100%, 99%);
  margin: -15px;
  margin-top: 0px;
}

.form-title {
  font-size: 1.2em;
  color: rgb(22, 22, 22);
  border-bottom: 1px solid #cceeff;
  padding-bottom: 10px;
  margin-top: 0;
  margin-bottom: 15px;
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

.required {
  color: #dc3545;
}

.form-input,
.form-textarea {
  width: 100%;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 4px;
  box-sizing: border-box;
  font-size: 0.9em;
  transition: border-color 0.2s;
  background-color: #fff;
}

.form-textarea {
  min-height: 80px;
  resize: vertical;
  font-family: inherit;
}

.form-input:focus,
.form-textarea:focus {
  border-color: #4A90E2;
  outline: none;
  box-shadow: 0 0 0 2px rgba(74, 144, 226, 0.2);
}

/* Layout grids */
.input-row {
  display: grid;
  gap: 10px;
  margin-bottom: 15px;
}

.three-cols {
  grid-template-columns: 1fr 1fr 1fr;
}

.two-cols {
  grid-template-columns: 1fr 1fr;
}

.grid-spacer {
  min-height: 10px;
}

/* Top actions row */
.top-actions-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
  font-size: 0.9em;
  color: #343a40;
}

.checkbox-label {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.9rem;
  color: #495057;
  cursor: pointer;
}

.delete-btn {
  background: none;
  border: none;
  color: #adb5bd;
  font-size: 1.1em;
  cursor: pointer;
  padding: 5px;
  transition: color 0.15s;
}

.delete-btn:hover {
  color: #dc3545;
}

/* Form actions */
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

.btn:disabled {
  opacity: 0.65;
  cursor: not-allowed;
}

/* Display mode styles */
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
  padding-right: 15px;
}

.is-not-included {
  opacity: 0.6;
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
  color: #495057;
  margin-bottom: 5px;
}

.degree-name {
  font-weight: 500;
  font-style: italic;
  margin-right: 5px;
}

.location {
  color: #6c757d;
  font-size: 0.9em;
}

.gpa-display,
.classes-display {
  font-size: 0.9em;
  color: #495057;
  line-height: 1.5;
  margin-bottom: 5px;
}

.no-content-message {
  font-style: italic;
  color: #6c757d;
  font-size: 0.9em;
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
</style>
