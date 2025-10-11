<script setup>
import { ref } from 'vue'

// Base personal info fields (always visible)
const personalInfo = ref({
  name: '',
  email: '',
  phone: '',
  portfolio: '',
  linkedin: '',
  github: '',
  location: '',
  link: ''
})

</script>

<template>
  <div class="personal-info-card">
    <h2 class="card-title">Personal Information</h2>

    <div class="grid-container">
      <div class="form-group">
        <label for="name">Name</label>
        <input id="name" v-model="personalInfo.name" placeholder="Enter your name" />
      </div>

      <div class="form-group">
        <label for="email">Email</label>
        <input id="email" type="email" v-model="personalInfo.email" placeholder="Enter your email" />
      </div>

      <div class="form-group">
        <label for="phone">Phone Number</label>
        <input id="phone" v-model="personalInfo.phone" placeholder="Enter your phone number" />
      </div>

      <div class="form-group">
        <label for="location">Location</label>
        <input id="location" v-model="personalInfo.location" placeholder="Town/City, State" />
      </div>

      <div class="form-group">
        <label for="github">Website Portfolio</label>
        <input id="github" v-model="personalInfo.github" placeholder="Website Portfolio URL" />
      </div>

      <div class="form-group">
        <label for="linkedin">LinkedIn</label>
        <input id="linkedin" v-model="personalInfo.linkedin" placeholder="LinkedIn URL" />
      </div>
    </div>

    <div class="form-group">
        <label for="link">Additional Link</label>
        <input id="link" v-model="personalInfo.link" placeholder="Additional URL (e.g., GitHub Profile)" />
      </div>
    </div>
</template>

<style scoped>
.personal-info-card {
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  padding: 20px;
  max-width: 700px;
  background-color: #fff;
  box-shadow: 0 2px 8px rgba(0,0,0,0.05);
  font-family: 'Gill Sans', sans-serif;
}

.card-title {
  font-size: 1.5em;
  font-weight: 600;
  margin-bottom: 20px;
}

/* Two-column grid for main fields */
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

/* Additional fields section */
.additional-fields {
  margin-top: 20px;
}

.additional-field {
  display: grid;
  grid-template-columns: 1fr 1fr auto;
  gap: 10px;
  align-items: flex-end;
  margin-bottom: 10px;
}

.add-button {
  width: auto;
  background-color: #f0f0f0;
  color: #555;
  border: 1px solid #ddd;
  border-radius: 5px;
  padding: 10px 20px;
  font-size: 0.9em;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 5px;
}

.remove-button {
  width: 100px;
  background-color: #f0f0f0;
  color: #555;
  border: 1px solid #ddd;
  border-radius: 5px;
  padding: 10px 20px;
  font-size: 0.9em;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 5px;
}

.add-button:hover
{
  background-color: #dcdcdc;
  border-color: #ccc;
}

.remove-button:hover {
  background-color: #e74c3c;
  border-color: #ccc;
}

.add-button .icon {
  font-size: 1.2em;
  font-weight: bold;
}
</style>