<script setup>
import { defineProps } from 'vue'
const props = defineProps({ personalInfo: Object })
</script>

<template>
  <div class="personal-info-card">
    <h2 class="card-title">Personal Information</h2>

    <div class="grid-container">
      <div class="form-group">
        <label>Name</label>
        <input v-model="props.personalInfo.name" placeholder="Full Name" />
      </div>

      <div class="form-group">
        <label>Email</label>
        <input type="email" v-model="props.personalInfo.email" placeholder="Email" />
      </div>

      <div class="form-group">
        <label>Phone</label>
        <input v-model="props.personalInfo.phone" placeholder="Phone" />
      </div>

      <div class="form-group">
        <label>Location</label>
        <input v-model="props.personalInfo.location" placeholder="City, State" />
      </div>

      <div class="form-group">
        <label>Portfolio</label>
        <input v-model="props.personalInfo.portfolio" placeholder="Portfolio URL" />
      </div>

      <div class="form-group">
        <label>LinkedIn</label>
        <input v-model="props.personalInfo.linkedin" placeholder="LinkedIn URL" />
      </div>

      <div class="form-group">
        <label>GitHub</label>
        <input v-model="props.personalInfo.github" placeholder="GitHub URL" />
      </div>

      <div class="form-group">
        <label>Additional Link</label>
        <input v-model="props.personalInfo.link" placeholder="Additional URL" />
      </div>
    </div>
  </div>
</template>

<style scoped>
.personal-info-card {
  padding: 20px;
  background: #fff;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.05);
  font-family: 'Gill Sans', sans-serif;
}

.card-title {
  font-size: 1.5em;
  font-weight: 600;
  margin-bottom: 15px;
}

.grid-container {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 15px;
}

.form-group {
  display: flex;
  flex-direction: column;
}

label {
  font-weight: 500;
  margin-bottom: 5px;
}

input {
  padding: 10px;
  border-radius: 5px;
  border: 1px solid #ccc;
}
</style>
