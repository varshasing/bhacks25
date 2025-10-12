<template>
  <div class="education-card">
    <!-- Header with institution name and edit button -->
    <div class="education-header">
      <h3 class="institution-title">{{ data.institution || 'New Education Entry' }}</h3>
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
          <span class="degree">{{ data.degree || 'Degree not specified' }}</span>
          <span v-if="data.fieldOfStudy" class="field-separator">in</span>
          <span v-if="data.fieldOfStudy" class="field">{{ data.fieldOfStudy }}</span>
        </div>
        <div class="location-dates">
          <span class="location">{{ data.location || 'Location not specified' }}</span>
          <span v-if="data.location && (data.startDate || data.endDate)" class="separator">•</span>
          <span class="dates">{{ formatDateRange(data.startDate, data.endDate) }}</span>
        </div>
        <div v-if="data.gpa" class="gpa-info">
          <span class="gpa-label">GPA:</span>
          <span class="gpa-value">{{ data.gpa }}</span>
        </div>
        <div v-if="data.description" class="description">
          {{ data.description }}
        </div>
      </div>
    </div>

    <!-- Edit Mode -->
    <div v-else class="education-edit-form">
      <div class="form-group">
        <label class="field-label">Institution <span class="required">*</span></label>
        <input
          v-model="editData.institution"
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
          <label class="field-label">Field of Study</label>
          <input
            v-model="editData.fieldOfStudy"
            type="text"
            class="field-input"
            placeholder="Computer Science"
          >
        </div>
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
          >
        </div>
      </div>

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
        <label class="field-label">Additional Details</label>
        <textarea
          v-model="editData.description"
          class="field-textarea"
          rows="3"
          placeholder="Relevant coursework, achievements, honors, activities, etc."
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

const props = defineProps({
  data: {
    type: Object,
    default: () => ({})
  },
  id: {
    required: true
  }
});

const emit = defineEmits(['update', 'delete']);

const isEditing = ref(false);
const isUpdating = ref(false);
const editData = reactive({});

// Initialize component
onMounted(() => {
  console.log('[EducationElement] Mounted with data:', props.data);
  // If this is a new education item, start in edit mode
  if (!props.data.institution && !props.data.degree) {
    resetEditData();
    isEditing.value = true;
  } else {
    resetEditData();
  }
});

function resetEditData() {
  Object.assign(editData, {
    institution: props.data.institution || '',
    location: props.data.location || '',
    degree: props.data.degree || '',
    fieldOfStudy: props.data.fieldOfStudy || '',
    startDate: props.data.startDate || '',
    endDate: props.data.endDate || '',
    gpa: props.data.gpa || '',
    description: props.data.description || ''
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
  if (!editData.institution || !editData.degree) {
    alert('Institution and degree are required');
    return;
  }

  isUpdating.value = true;
  try {
    console.log('[EducationElement] Saving education data:', editData);
    emit('update', { ...editData });
    isEditing.value = false;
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
    console.log('[EducationElement] Deleting education with ID:', props.id);
    emit('delete', props.id);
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
  const end = endDate ? formatDate(endDate) : 'Present';

  if (start && end) {
    return `${start} - ${end}`;
  } else if (start) {
    return start;
  } else if (end !== 'Present') {
    return end;
  }

  return 'Dates not specified';
}
</script>

<style scoped>
/* Main Card Container - Exact match to personal info */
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

/* Header Section - Match personal info header */
.education-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px 24px 16px 24px;
  border-bottom: 1px solid #f0f2f5;
  background: #ffffff;
}

.institution-title {
  margin: 0;
  font-size: 1.25rem;
  font-weight: 600;
  color: #333;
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
  font-weight: 500;
  color: #333;
}

.field-separator {
  margin: 0 6px;
  color: #6c757d;
  font-weight: normal;
}

.field {
  color: #495057;
  font-weight: 400;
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
  font-weight: 500;
}

.gpa-value {
  color: #495057;
  font-weight: 500;
}

.description {
  color: #495057;
  font-size: 0.875rem;
  line-height: 1.5;
  margin-top: 4px;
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
  font-weight: 600;
  color: #495057;
  font-size: 0.875rem;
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
  color: #6c757d;
}

.field-textarea {
  resize: vertical;
  min-height: 80px;
  font-family: inherit;
}

/* Action Buttons - Matching Personal Info Style */
.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
  margin-top: 32px;
  padding-top: 20px;
  border-top: 1px solid #dee2e6;
}

.btn {
  padding: 10px 20px;
  border-radius: 4px;
  font-size: 0.875rem;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.15s ease-in-out;
  text-align: center;
  text-decoration: none;
  display: inline-block;
  border: 1px solid transparent;
}

.cancel-btn {
  background-color: #f8f9fa;
  color: #6c757d;
  border-color: #ced4da;
}

.cancel-btn:hover {
  background-color: #e9ecef;
  border-color: #adb5bd;
}

.delete-btn {
  background-color: #dc3545;
  color: white;
  border-color: #dc3545;
}

.delete-btn:hover {
  background-color: #c82333;
  border-color: #bd2130;
}

.save-btn {
  background-color: #007bff;
  color: white;
  border-color: #007bff;
}

.save-btn:hover {
  background-color: #0056b3;
  border-color: #004085;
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
    gap: 12px;
    padding: 16px 20px;
  }

  .edit-button {
    align-self: flex-end;
  }

  .education-display {
    padding: 0 20px 20px 20px;
  }

  .education-edit-form {
    padding: 20px;
  }

  .form-row {
    flex-direction: column;
    gap: 0;
  }

  .form-row .form-group {
    margin-bottom: 20px;
  }

  .form-actions {
    flex-direction: column-reverse;
    gap: 8px;
  }

  .btn {
    width: 100%;
  }

  .location-dates {
    flex-direction: column;
    align-items: flex-start;
    gap: 4px;
  }

  .separator {
    display: none;
  }
}

@media (max-width: 480px) {
  .education-header,
  .education-display,
  .education-edit-form {
    padding-left: 16px;
    padding-right: 16px;
  }
}
</style>
