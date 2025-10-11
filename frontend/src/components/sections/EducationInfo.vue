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
  background-color: #f5f5f5;
  cursor: not-allowed;
}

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
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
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
