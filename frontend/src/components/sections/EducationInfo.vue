<script setup>
import { defineProps } from 'vue'
const props = defineProps({ educationList: Array })
</script>

<template>
  <div class="education-card">
    <h2 class="card-title">Education</h2>

    <div v-for="(edu, index) in props.educationList" :key="index" class="education-entry">
      <div class="form-group">
        <label>School</label>
        <input v-model="edu.school" placeholder="School Name" />
      </div>
      <div class="form-group">
        <label>Degree</label>
        <input v-model="edu.degree" placeholder="Degree" />
      </div>
      <div class="form-group">
        <label>GPA</label>
        <input v-model="edu.gpa" placeholder="GPA" />
      </div>
      <div class="form-group">
        <label>Location</label>
        <input v-model="edu.location" placeholder="Location" />
      </div>
      <div class="form-group">
        <label>Start Date</label>
        <input type="month" v-model="edu.startDate" />
      </div>
      <div class="form-group">
        <label>End Date</label>
        <input type="month" v-model="edu.endDate" :disabled="edu.inUse" />
      </div>
      <div class="form-group">
        <label>
          Currently Enrolled
          <input type="checkbox" v-model="edu.inUse" />
        </label>
      </div>
    </div>

    <button @click="props.educationList.push({ school:'', degree:'', gpa:'', location:'', startDate:'', endDate:'', inUse:false })">
      Add Education
    </button>
  </div>
</template>

<style scoped>
.education-card {
  padding: 20px;
  background: #fff;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}

.card-title {
  font-size: 1.5em;
  font-weight: 600;
  margin-bottom: 15px;
}

.education-entry {
  margin-bottom: 15px;
  border-bottom: 1px solid #eee;
  padding-bottom: 10px;
}

.form-group {
  display: flex;
  flex-direction: column;
  margin-bottom: 8px;
}

label {
  font-weight: 500;
  margin-bottom: 3px;
}

input {
  padding: 8px;
  border-radius: 5px;
  border: 1px solid #ccc;
}

button {
  margin-top: 10px;
  padding: 10px;
  border: none;
  background: #4f46e5;
  color: white;
  border-radius: 5px;
  cursor: pointer;
}

button:hover {
  background: #3b38c4;
}
</style>
