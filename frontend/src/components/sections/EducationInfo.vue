<<<<<<< HEAD
<template>
  <div class="component-card">
    <div class="card-header">
      <div class="card-title">Education</div>
      <button class="add-button" @click="addEducation">
        <span class="icon">+</span> Add Education
      </button>
    </div>

    <div v-if="educationItems.length === 0" class="no-element-message">
      Click "Add Education" to get started!
    </div>

    <div v-else class="element-list-wrapper">
      <div v-for="item in educationItems" :key="item.id" class="education-item-card">

        <form v-if="item.isEditing" @submit.prevent="handleSubmit(item)" class="input-form-container">
          <h3 class="form-title">Edit Education</h3>

          <div class="input-group">
            <label>School or Institution Name</label>
            <input type="text" v-model="item.school" placeholder="e.g., Boston University" class="form-input" required />
          </div>

          <div class="input-group">
            <label>Degree</label>
            <input type="text" v-model="item.degree" placeholder="e.g., B.S. in Computer Science" class="form-input" required />
          </div>

          <div class="input-row three-cols">
            <div class="input-group">
              <label>GPA</label>
              <input type="text" v-model="item.gpa" placeholder="e.g., 3.8/4.0" class="form-input" />
            </div>
            <div class="input-group">
              <label>Location</label>
              <input type="text" v-model="item.location" placeholder="e.g., Boston, MA" class="form-input" />
            </div>
            <div class="grid-spacer"></div>
          </div>

          <div class="input-row three-cols">
            <div class="input-group">
              <label>Start Date</label>
              <input type="text" v-model="item.startDate" placeholder="e.g., 2015" class="form-input" />
            </div>
            <div class="input-group">
              <label>End Date</label>
              <input type="text" v-model="item.endDate" placeholder="e.g., 2019" class="form-input" :disabled="item.currentlyStudying" />
            </div>
            <div class="input-group checkbox-group">
              <label class="checkbox-label">
                <input type="checkbox" v-model="item.currentlyStudying">
                Currently Studying
              </label>
            </div>
          </div>

          <div class="input-group">
            <label>Relevant Classes</label>
            <textarea
              v-model="item.classes"
              placeholder="e.g., Data Structures, Algorithms, Web Development, Machine Learning"
              class="form-input text-area"
              rows="3"
            ></textarea>
            <small class="form-text text-muted">List your relevant courses, separated by commas</small>
          </div>

          <div class="form-actions">
            <button type="button" class="btn btn-cancel" @click="cancelEdit(item)">Cancel</button>
            <button type="submit" class="btn btn-submit">Save & Display</button>
          </div>
        </form>

        <div v-else>
          <div class="display-header-actions-outside">
            <input type="checkbox" v-model="item.inUse" class="display-checkbox" title="Include/Exclude from Resume">
            <button class="action-btn edit-btn" @click="item.isEditing = true">✎</button>
            <button class="action-btn delete-btn-display" @click="handleDelete(item.id)" title="Delete Item">🗑️</button>
          </div>

          <div class="display-mode-card" :class="{ 'is-not-included': !item.inUse }">
            <div class="display-content">
              <div class="display-header">
                <h4 class="degree-name">{{ item.degree }}</h4>
                <span class="dates">{{ item.startDate }} - {{ item.currentlyStudying ? 'Present' : item.endDate }}</span>
              </div>

              <div class="display-meta">
                <span class="school-name">{{ item.school }}</span>
              </div>

              <div v-if="item.gpa" class="gpa-info">
                GPA: {{ item.gpa }}
              </div>

              <div v-if="item.classes" class="classes-info">
                <div class="classes-label">Relevant Classes:</div>
                <div class="classes-content">{{ item.classes }}</div>
              </div>
            </div>

            <div v-if="!item.inUse" class="not-included-overlay">EXCLUDED</div>
          </div>
        </div>

      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const educationItems = ref([])

function addEducation() {
  const newId = Date.now()
  educationItems.value.push({
    id: newId,
    school: '',
    degree: '',
    gpa: '',
    location: '',
    startDate: '',
    endDate: '',
    currentlyStudying: false,
    classes: '', // Added classes field
    inUse: true,
    isEditing: true
  })
}

function handleSubmit(item) {
  if (!item.school || !item.degree) {
    alert("Please fill out the required fields (School and Degree).");
    return;
  }

  item.isEditing = false
  console.log("Education data saved:", item)
}

function cancelEdit(item) {
  if (item.school.trim() === '' && item.degree.trim() === '') {
    handleDelete(item.id)
  } else {
    item.isEditing = false
  }
}

function handleDelete(idToDelete) {
  if (confirm('Are you sure you want to delete this education item?')) {
    educationItems.value = educationItems.value.filter(item => item.id !== idToDelete)
    console.log(`Education item ${idToDelete} deleted.`)
  }
}
</script>

<style scoped>
/*
|----------------------------------------------------------
| BASE CONTAINER STYLES (Matching BaseSection.vue)
|----------------------------------------------------------
*/
.component-card {
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  margin-top: 0;
  margin-left: 20px;
  margin-right: 20px;
  margin-bottom: 20px;
  padding: 15px;
  background-color: #fff;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-left: 15px;
  font-weight: 600;
}

.card-title {
  color: #333;
  font-size: 1.3em;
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

.no-element-message {
  text-align: center;
  padding: 20px;
  color: #6c757d;
  border: 1px dashed #e0e0e0;
  border-radius: 4px;
  margin-top: 10px;
}

/*
|----------------------------------------------------------
| ITEM CARD STYLES (Matching ExperienceElement.vue)
|----------------------------------------------------------
*/
.education-item-card {
  padding: 15px;
  position: relative;
}

/*
|----------------------------------------------------------
| EDIT FORM STYLES
|----------------------------------------------------------
*/
.input-form-container {
  padding: 20px;
  background-color: #f8fcff;
  margin: -15px;
  margin-top: 0px;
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
=======
<script setup>
import { ref } from 'vue'

const educationInfo = ref({
  school: '',
  degree: '',
  gpa: '',
  location: '',
  startDate: '',
  endDate: '',
  inUse: false,
  classes: []
})
</script>

<template>
  <div class="education-card">
    <h2 class="card-title">Education</h2>

    <div class="grid-container">
      <div class="form-group">
        <label for="school">School or Institution Name</label>
        <input id="school" v-model="educationInfo.school" placeholder="e.g., Boston University" />
      </div>

      <div class="form-group">
        <label for="degree">Degree</label>
        <input id="degree" v-model="educationInfo.degree" placeholder="e.g., B.S. in Computer Science" />
      </div>

      <div class="form-group">
        <label for="gpa">GPA</label>
        <input id="gpa" v-model="educationInfo.gpa" placeholder="e.g., 3.6 / 4.0" />
      </div>

      <div class="form-group">
        <label for="location">Location</label>
        <input id="location" v-model="educationInfo.location" placeholder="e.g., Boston, MA" />
      </div>

      <div class="form-group">
        <label for="startDate">Start Date</label>
        <input id="startDate" type="month" v-model="educationInfo.startDate" />
      </div>

      <div class="form-group end-date-group">
        <label for="endDate">End Date</label>
        <input id="endDate" type="month" v-model="educationInfo.endDate" :disabled="educationInfo.inUse" />

        <!-- Toggle sits right under End Date -->
        <div class="toggle-under-enddate">
          <label class="toggle-label" for="inUse">Currently Studying</label>
          <label class="switch">
            <input id="inUse" type="checkbox" v-model="educationInfo.inUse" />
            <span class="slider"></span>
          </label>
        </div>
      </div>
    </div>

    <p v-if="educationInfo.inUse" class="status-text">🎓 Currently enrolled</p>
  </div>
</template>

<style scoped>
.education-card {
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  padding: 20px;
  max-width: 700px;
  background-color: #fff;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
  font-family: 'Gill Sans', sans-serif;
}

.card-title {
  font-size: 1.5em;
  font-weight: 600;
  margin-bottom: 20px;
  color: #333;
}

/* Two-column grid layout */
.grid-container {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 15px;
  margin-bottom: 20px;
}

.form-group {
  display: flex;
  flex-direction: column;
}

label {
  font-weight: 500;
  margin-bottom: 5px;
  color: #333;
}

input {
  padding: 10px;
  border: 1px solid #ccc;
  border-radius: 5px;
}

input:disabled {
>>>>>>> 8fca08d (finished education info section)
  background-color: #f5f5f5;
  cursor: not-allowed;
}

<<<<<<< HEAD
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

/*
|----------------------------------------------------------
| OUTSIDE ACTION ICONS
|----------------------------------------------------------
*/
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

/*
|----------------------------------------------------------
| DISPLAY MODE STYLES
|----------------------------------------------------------
*/
.display-mode-card {
  border: 1px solid #ced4da;
  border-radius: 6px;
  padding: 15px;
  background-color: #ffffff;
  position: relative;
  box-shadow: 0 1px 4px rgba(0, 0, 0, 0.05);
  padding-right: 15px;
}

.is-not-included {
  opacity: 0.6;
}

.not-included-overlay {
  position: absolute;
=======
/* === TOGGLE directly under End Date === */
.end-date-group {
  position: relative;
}

.toggle-under-enddate {
  display: flex;
  flex-direction: column;
  align-items: center;
  margin-top: 10px;
}

.toggle-label {
  font-size: 0.9em;
  color: #333;
  margin-bottom: 5px;
}

/* Toggle switch */
.switch {
  position: relative;
  display: inline-block;
  width: 45px;
  height: 24px;
}

.switch input {
  opacity: 0;
  width: 0;
  height: 0;
}

.slider {
  position: absolute;
  cursor: pointer;
>>>>>>> 8fca08d (finished education info section)
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
<<<<<<< HEAD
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
=======
  background-color: #ccc;
  border-radius: 24px;
  transition: 0.3s;
}

.slider:before {
  position: absolute;
  content: "";
  height: 18px;
  width: 18px;
  left: 3px;
  bottom: 3px;
  background-color: white;
  border-radius: 50%;
  transition: 0.3s;
}

input:checked + .slider {
  background-color: #4f46e5;
}

input:checked + .slider:before {
  transform: translateX(21px);
}

/* Status message */
.status-text {
  color: #4f46e5;
  font-weight: 500;
  margin-top: 15px;
  text-align: center;
}
</style>
>>>>>>> 8fca08d (finished education info section)
