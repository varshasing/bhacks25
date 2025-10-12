<template>
  <div class="education-card">
    <!-- Header with school name and edit button -->
    <div class="education-header">
      <div class="school-title">{{ school || 'New Education Entry' }}</div>
      <button
        v-if="!isEditing"
        @click="startEdit"
        class="edit-button"
        title="Edit Education"
      >
        Edit
      </button>
    </div>

    <!-- Display Mode -->
    <div v-if="!isEditing" class="education-display">
      <div class="education-summary">
        <div class="degree-field">
          <span class="degree">{{ degree || 'Degree not specified' }}</span>
        </div>
        <div class="location-dates">
          <span class="location">{{ location || 'Location not specified' }}</span>
          <span v-if="location && (startDate || endDate)" class="separator">•</span>
          <span class="dates">{{ formatDateRange(startDate, endDate) }}</span>
        </div>
        <div v-if="gpa" class="gpa-info">
          <span class="gpa-label">GPA:</span>
          <span class="gpa-value">{{ gpa }}</span>
        </div>
        <div v-if="classes" class="classes-info">
          <strong>Relevant Classes:</strong> {{ classes }}
        </div>
      </div>
    </div>

    <!-- Edit Mode -->
    <div v-else class="education-edit-form">
      <div class="form-group">
        <label class="field-label">School or Institution <span class="required">*</span></label>
        <input
          v-model="editData.school"
          type="text"
          class="field-input"
          placeholder="University/School name"
          required
        >
      </div>

      <div class="form-row">
        <div class="form-group">
          <label class="field-label">Degree <span class="required">*</span></label>
          <input
            v-model="editData.degree"
            type="text"
            class="field-input"
            placeholder="Bachelor of Science"
            required
          >
        </div>
        <div class="form-group">
          <label class="field-label">Location</label>
          <input
            v-model="editData.location"
            type="text"
            class="field-input"
            placeholder="City, State"
          >
        </div>
      </div>

      <div class="form-row">
        <div class="form-group">
          <label class="field-label">Start Date</label>
          <input
            v-model="editData.startDate"
            type="date"
            class="field-input"
          >
        </div>
        <div class="form-group">
          <label class="field-label">End Date</label>
          <input
            v-model="editData.endDate"
            type="date"
            class="field-input"
            :disabled="editData.currentlyStudying"
          >
        </div>
      </div>

      <div class="form-row">
        <div class="form-group">
          <label class="field-label">GPA</label>
          <input
            v-model="editData.gpa"
            type="text"
            class="field-input"
            placeholder="3.75"
          >
        </div>
        <div class="form-group">
          <label class="checkbox-label">
            <input
              v-model="editData.currentlyStudying"
              type="checkbox"
            >
            Currently Studying
          </label>
        </div>
      </div>

      <div class="form-group">
        <label class="field-label">Relevant Classes</label>
        <textarea
          v-model="editData.classes"
          class="field-textarea"
          rows="3"
          placeholder="Data Structures, Algorithms, Web Development"
        ></textarea>
      </div>

      <!-- Action Buttons -->
      <div class="form-actions">
        <button @click="cancelEdit" class="btn btn-cancel" :disabled="isUpdating">
          Cancel
        </button>
        <button @click="deleteEducation" class="btn btn-delete" :disabled="isUpdating">
          Delete
        </button>
        <button @click="saveEducation" class="btn btn-primary" :disabled="isUpdating">
          {{ isUpdating ? 'Saving...' : 'Save & Display' }}
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue';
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
  isEditing: { type: Boolean, default: false },
  type: { type: String, default: 'Education' }
});

const emit = defineEmits(['dataSubmit', 'deleteItem']);

const isEditing = ref(props.isEditing);
const isUpdating = ref(false);
const editData = reactive({});

// Initialize component
onMounted(() => {
  console.log('[EducationInfo] Mounted with props:', props);
  resetEditData();

  // If this is a new education item, start in edit mode
  if (!props.school && !props.degree) {
    console.log('[EducationInfo] New education entry detected, entering edit mode');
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
    classes: props.classes || ''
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
      end_date: editData.currentlyStudying ? 'Present' : editData.endDate,
      gpa: editData.gpa,
      classes: editData.classes,
      inUse: props.inUse
    };

    // Make API call to update
    await axios.put(`/api/v1/section/${props.sectionId}/element/${props.id}`, apiData);

    // Create the data to emit back to BaseSection
    const updatedData = {
      id: props.id,
      sectionId: props.sectionId,
      school: editData.school,
      degree: editData.degree,
      location: editData.location,
      startDate: editData.startDate,
      endDate: editData.currentlyStudying ? 'Present' : editData.endDate,
      currentlyStudying: editData.currentlyStudying,
      gpa: editData.gpa,
      classes: editData.classes,
      inUse: props.inUse,
      isEditing: false, // Turn off editing
      sectionType: 'EducationInfo',
      type: 'Education'
    };

    emit('dataSubmit', updatedData);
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

function formatDateRange(startDate, endDate) {
  if (!startDate && !endDate) return 'Dates not specified';

  const formatDate = (dateStr) => {
    if (!dateStr) return '';
    const date = new Date(dateStr);
    return date.toLocaleDateString('en-US', { year: 'numeric', month: 'short' });
  };

  const start = formatDate(startDate);
  const end = endDate === 'Present' ? 'Present' : formatDate(endDate);

  if (start && end) {
    return `${start} - ${end}`;
  } else if (start) {
    return start;
  } else if (end) {
    return end;
  }

  return 'Dates not specified';
}
</script>

<style scoped>
/* Main Card Container */
.education-card {
  background: #ffffff;
  border: 1px solid #e1e5e9;
  border-radius: 8px;
  margin-bottom: 20px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.04);
  transition: all 0.2s ease;
}

.education-card:hover {
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.08);
}

/* Header Section */
.education-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px 24px 16px 24px;
  border-bottom: 1px solid #f0f2f5;
  background: #ffffff;
  background-color: hsl(206, 100%, 99%);

}

.school-title {
  margin: 0;
  font-size: 1.2rem;
  font-weight: 600;
  color: #333;
    background-color: hsl(206, 100%, 99%);

  line-height: 1.3;
}

.edit-button {
  background: #007bff;
  color: white;
  border: none;
  padding: 0.375rem 0.75rem;
  border-radius: 0.25rem;
  font-size: 0.875rem;
  font-weight: 400;
  cursor: pointer;
  transition: all 0.15s ease-in-out;
}

.edit-button:hover {
  background: #0056b3;
}

/* Display Mode */
.education-display {
  padding: 0 24px 24px 24px;
}

.education-summary {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.degree-field {
  font-size: 1rem;
  line-height: 1.4;
}

.degree {
  color: #333;
}

.location-dates {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 0.875rem;
  color: #6c757d;
}

.separator {
  color: #dee2e6;
}

.gpa-info {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 0.875rem;
}

.gpa-label {
  color: #6c757d;
}

.gpa-value {
  color: #495057;
}

.classes-info {
  font-size: 0.875rem;
  color: #495057;
  line-height: 1.5;
}

/* Edit Form Styles - Exact match to personal info form */
.education-edit-form {
  padding: 1.5rem;
  background-color: hsl(206, 100%, 99%);
}

.form-group {
  margin-bottom: 1rem;
}

.form-row {
  display: flex;
  gap: 1rem;
  margin-bottom: 1rem;
}

.form-row .form-group {
  flex: 1;
  margin-bottom: 0;
}

.field-label {
  display: block;
  margin-bottom: 0.5rem;
  color: #495057;
  font-size: 0.875rem;
}

.checkbox-label {
  display: flex;
  align-items: center;
  gap: 8px;
  color: #495057;
  font-size: 0.875rem;
  cursor: pointer;
  margin-top: 0.5rem;
}

.checkbox-label input[type="checkbox"] {
  transform: scale(1.1);
  cursor: pointer;
}

.required {
  color: #dc3545;
}

.field-input,
.field-textarea {
  display: block;
  width: 100%;
  padding: 0.375rem 0.75rem;
  font-size: 1rem;
  font-weight: 400;
  line-height: 1.5;
  color: #495057;
  background-color: #fff;
  background-clip: padding-box;
  border: 1px solid #ced4da;
  border-radius: 0.25rem;
  transition: border-color 0.15s ease-in-out, box-shadow 0.15s ease-in-out;
  box-sizing: border-box;
}

.field-input:focus,
.field-textarea:focus {
  color: #495057;
  background-color: #fff;
  border-color: #80bdff;
  outline: 0;
  box-shadow: 0 0 0 0.2rem rgba(0, 123, 255, 0.25);
}

.field-input::placeholder,
.field-textarea::placeholder {
  color: #6c757d;
  opacity: 1;
}

.field-textarea {
  resize: vertical;
  font-family: inherit;
}

/* Action Buttons - Matching Personal Info Style */
.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 0.5rem;
  margin-top: 1.5rem;
  padding-top: 1rem;
  border-top: 1px solid #dee2e6;
}

.btn {
  display: inline-block;
  font-weight: 400;
  color: #212529;
  text-align: center;
  vertical-align: middle;
  cursor: pointer;
  background-color: transparent;
  border: 1px solid transparent;
  padding: 0.375rem 0.75rem;
  font-size: 1rem;
  line-height: 1.5;
  border-radius: 0.25rem;
  transition: color 0.15s ease-in-out, background-color 0.15s ease-in-out, border-color 0.15s ease-in-out, box-shadow 0.15s ease-in-out;
  text-decoration: none;
}

.btn-cancel {
  color: #6c757d;
  border-color: #6c757d;
}

.btn-cancel:hover {
  color: #545b62;
  border-color: #545b62;
}

.btn-delete {
  color: #dc3545;
  border-color: #dc3545;
}

.btn-delete:hover {
  color: #fff;
  background-color: #dc3545;
  border-color: #dc3545;
}

.btn-primary {
  color: #fff;
  background-color: #007bff;
  border-color: #007bff;
}

.btn-primary:hover {
  color: #fff;
  background-color: #0069d9;
  border-color: #0062cc;
}

.btn:disabled {
  opacity: 0.65;
  cursor: not-allowed;
}

/* Responsive Design */
@media (max-width: 768px) {
  .education-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.75rem;
    padding: 1rem;
  }

  .edit-button {
    align-self: flex-end;
  }

  .education-display {
    padding: 0 1rem 1rem 1rem;
  }

  .education-edit-form {
    padding: 1rem;
  }

  .form-row {
    flex-direction: column;
    gap: 0;
  }

  .form-row .form-group {
    margin-bottom: 1rem;
  }

  .form-actions {
    flex-direction: column-reverse;
    gap: 0.5rem;
  }

  .btn {
    width: 100%;
  }

  .location-dates {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.25rem;
  }

  .separator {
    display: none;
  }
}

@media (max-width: 480px) {
  .education-header,
  .education-display,
  .education-edit-form {
    padding-left: 1rem;
    padding-right: 1rem;
  }
}
</style>
