<script setup>
import { ref, defineEmits, defineExpose } from 'vue';

const emit = defineEmits(['dataSubmit', 'deleteItem']);

const props = defineProps({
  id: { type: Number, required: true },
  initialCompany: { type: String, default: '' },
  initialTitle: { type: String, default: '' },
  initialCity: { type: String, default: '' },
  initialStart: { type: String, default: 'Jan 2023' },
  initialEnd: { type: String, default: 'Present' },
  initialDescriptions: { type: Array, default: () => [''] },
  initialInUse: { type: Boolean, default: true },
});

// --- LOCAL REACTIVE STATE ---
const itemData = ref({
  inUse: props.initialInUse,
  company: props.initialCompany,
  title: props.initialTitle,
  cityState: props.initialCity,
  startDate: props.initialStart,
  endDate: props.initialEnd,
  descriptions: props.initialDescriptions.length === 0 ? [''] : props.initialDescriptions,
});

const isEditing = ref(props.initialCompany.trim() === '' || props.initialTitle.trim() === '');


// --- METHODS ---

function addBulletPoint() {
  if (itemData.value.descriptions[itemData.value.descriptions.length - 1].trim() !== '') {
    itemData.value.descriptions.push('');
  }
}

function removeBulletPoint(index) {
  if (itemData.value.descriptions.length > 1) {
    itemData.value.descriptions.splice(index, 1);
  } else {
    itemData.value.descriptions[0] = '';
  }
}

function handleSubmit() {
    itemData.value.descriptions = itemData.value.descriptions.filter(desc => desc.trim() !== '');
    if (itemData.value.descriptions.length === 0) {
        itemData.value.descriptions.push('');
    }

    emit('dataSubmit', itemData.value);
    isEditing.value = false;
    console.log(`Experience item ${props.id} data submitted and displayed.`);
}

function handleDelete() {
    if (confirm('Are you sure you want to delete this experience item?')) {
        emit('deleteItem', props.id);
    }
}

function cancelEdit() {
    // If the element is new (empty), canceling should delete it
    if (props.initialCompany.trim() === '' && props.initialTitle.trim() === '') {
        handleDelete();
    } else {
        // If it's an existing element, just switch back to display mode
        isEditing.value = false;
    }
}


defineExpose({ itemData, handleSubmit });
</script>

<template>
  <div class="experience-item-card">

    <form v-if="isEditing" @submit.prevent="handleSubmit" class="input-form-container">

        <h3 class="form-title">Edit Experience Element</h3>

        <div class="top-actions-row">
          <label class="checkbox-label">
            <input type="checkbox" v-model="itemData.inUse">
            Include in resume
          </label>
          <button type="button" class="delete-btn" @click="handleDelete" title="Delete Item">
            <span class="icon">🗑️</span>
          </button>
        </div>

        <div class="input-group">
          <label>Company Name:</label>
          <input type="text" v-model="itemData.company" placeholder="e.g., Google" class="form-input" required />
        </div>

        <div class="input-group">
          <label>Job Title:</label>
          <input type="text" v-model="itemData.title" placeholder="e.g., Software Engineer" class="form-input" required />
        </div>

        <div class="input-row four-cols">
            <div class="input-group">
              <label>City/State:</label>
              <input type="text" v-model="itemData.cityState" placeholder="e.g., Boston, MA" class="form-input" />
            </div>
            <div class="input-group">
              <label>Start Date:</label>
              <input type="text" v-model="itemData.startDate" placeholder="e.g., Jan 2023" class="form-input" />
            </div>
            <div class="input-group">
              <label>End Date:</label>
              <input type="text" v-model="itemData.endDate" placeholder="e.g., Present" class="form-input" />
            </div>
            <div class="grid-spacer"></div>
        </div>

        <div class="descriptions-container is-editable">
          <label>Bullet Points:</label>
          <div v-for="(desc, index) in itemData.descriptions" :key="index" class="bullet-row">
            <textarea
              v-model="itemData.descriptions[index]"
              :placeholder="`• Bullet point ${index + 1}`"
              class="bullet-textarea"
              rows="1"
              @keydown.enter.exact.prevent="addBulletPoint"
            ></textarea>

            <button v-if="itemData.descriptions.length > 1 || index > 0" type="button" @click="removeBulletPoint(index)" class="remove-bullet-btn" title="Remove bullet">
                ×
            </button>
          </div>

          <button type="button" class="add-bullet-btn" @click="addBulletPoint">
            + Add bullet point
          </button>


        </div>

        <div class="form-actions">
            <button type="button" class="btn btn-cancel" @click="cancelEdit">Cancel</button>
            <button type="submit" class="btn btn-submit">Save & Display</button>
        </div>

    </form>

    <div v-else class="display-mode-card" :class="{'is-not-included': !itemData.inUse}">
        <div class="display-header-actions">
            <input type="checkbox" v-model="itemData.inUse" class="display-checkbox" title="Include/Exclude from Resume">
            <button class="action-btn edit-btn" @click="isEditing = true">✎</button>
            <button class="action-btn delete-btn-display" @click="handleDelete" title="Delete Item">🗑️</button>
        </div>

        <div class="display-content">
            <div class="display-header">
                <h4 class="job-title">{{ itemData.title }}</h4>
                <span class="dates">{{ itemData.startDate }} – {{ itemData.endDate }}</span>
            </div>

            <div class="display-meta">
                <span class="company-name">{{ itemData.company }}</span>
                <span v-if="itemData.cityState" class="location">({{ itemData.cityState }})</span>
            </div>

            <ul class="description-list">
                <li v-for="(desc, index) in itemData.descriptions.filter(d => d.trim().length > 0)" :key="index">
                    {{ desc }}
                </li>
            </ul>

            <p v-if="itemData.descriptions.filter(d => d.trim().length > 0).length === 0" class="no-bullets-message">
                No description bullets added. Click ✎ to edit.
            </p>
        </div>

        <div v-if="!itemData.inUse" class="not-included-overlay">EXCLUDED</div>
    </div>

  </div>
</template>

<style scoped>
/*
|----------------------------------------------------------
| BASE CARD STYLES
|----------------------------------------------------------
*/
.experience-item-card {
  padding: 15px;
  position: relative;
}

/*
|----------------------------------------------------------
| EDIT FORM STYLES (Replicated from original BaseSection.vue form)
|----------------------------------------------------------
*/
.input-form-container {
  padding: 20px;
  background-color: #f8fcff;
  margin: -15px; /* Adjust to sit flush with the card */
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

.form-input,
.form-textarea {
  width: 100%;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 4px;
  box-sizing: border-box;
  font-size: 0.9em;
  transition: border-color 0.2s;
  background-color: #fff; /* Ensure inputs are white against the blue background */
}

.form-textarea {
  min-height: 80px;
  resize: vertical;
}

.form-input:focus,
.form-textarea:focus {
  border-color: #4A90E2;
  outline: none;
  box-shadow: 0 0 0 2px rgba(74, 144, 226, 0.2);
}

/* Experience Element Specific Layout */
.input-row {
  display: grid;
  gap: 10px;
  margin-bottom: 10px;
}
.input-row.full-width {
  grid-template-columns: 1fr;
}
.two-cols {
  grid-template-columns: 1fr 1fr;
}
.four-cols {
  grid-template-columns: 2fr 1.5fr 1fr 0.1fr;
  align-items: center;
}
.grid-spacer {
    min-height: 10px;
}

/* Top Actions (Adjusted for blue form) */
.top-actions-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
  font-size: 0.9em;
  color: #343a40;
}
.delete-btn { /* Use generic delete button from BaseSection style */
  background: none;
  border: none;
  color: #adb5bd;
  font-size: 1.1em;
  cursor: pointer;
  padding: 5px;
  transition: color 0.15s;
}
.delete-btn:hover { color: #dc3545; }

/* Bullet Points Container */
.descriptions-container {
  border: 1px solid #cceeff; /* Match form border */
  border-radius: 4px;
  padding: 15px;
  margin-top: 15px;
  position: relative;
  background-color: #ffffff; /* Make bullet container white */
}
.bullet-textarea {
    flex-grow: 1;
    border: none;
    resize: none;
    padding: 0;
    padding-left: 5px;
    font-size: 0.95em;
    line-height: 1.5;
    background: transparent;
    white-space: pre-wrap;
    min-height: 25px;
}
.bullet-row { margin-bottom: 5px; display: flex; align-items: flex-start;}
.remove-bullet-btn { background: none; border: none; color: #adb5bd; font-size: 1.2em; cursor: pointer; line-height: 1; padding: 2px 5px; transition: color 0.15s;}
.add-bullet-btn { background: none; border: none; color: #6c757d; font-weight: 500; font-size: 0.9em; padding: 5px 0; cursor: pointer; display: block; margin-left: 5px; transition: color 0.15s;}

/* Button Actions (Replicated from original BaseSection.vue form) */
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


/*
|----------------------------------------------------------
| DISPLAY MODE STYLES (Unchanged)
|----------------------------------------------------------
*/
.display-mode-card { border: 1px solid #ced4da; border-radius: 6px; padding: 15px; background-color: #ffffff; position: relative; }
.display-header-actions { position: absolute; top: 10px; right: 10px; display: flex; gap: 8px; align-items: center; }
.action-btn { background: none; border: none; color: #6c757d; cursor: pointer; font-size: 0.9em; transition: color 0.15s; }
.edit-btn:hover { color: #007bff; }
.delete-btn-display:hover { color: #dc3545; }
.display-content { padding-top: 5px; }
.display-header { display: flex; justify-content: space-between; margin-bottom: 2px; }
.job-title { font-size: 1.1em; font-weight: 600; color: #343a40; margin: 0; }
.dates { font-size: 0.9em; font-weight: 400; color: #495057; white-space: nowrap; }
.display-meta { display: flex; font-size: 0.95em; color: #495057; margin-bottom: 5px; }
.company-name { font-weight: 500; margin-right: 5px; }
.location { color: #6c757d; font-size: 0.9em; }
.description-list { list-style-type: disc; padding-left: 20px; margin-top: 5px; margin-bottom: 5px; color: #495057; font-size: 0.9em; line-height: 1.5; }
.not-included-overlay { position: absolute; top: 0; left: 0; right: 0; bottom: 0; background: rgba(255, 255, 255, 0.7); color: #dc3545; font-size: 1.2em; font-weight: bold; display: flex; align-items: center; justify-content: center; border-radius: 6px; pointer-events: none; opacity: 0.9; }
</style>