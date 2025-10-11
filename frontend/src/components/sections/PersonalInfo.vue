<template>
  <div class="component-card">
    <div class="card-header">
      <div class="card-title">Personal Information</div>
    </div>

    <div class="personal-info-item-card">

      <form v-if="isEditing" @submit.prevent="handleSubmit" class="input-form-container">
        <h3 class="form-title">Edit Personal Information</h3>

        <div class="input-group">
          <label>Name <span class="required">*</span></label>
          <input type="text" v-model="personalInfo.name" placeholder="Full Name" class="form-input" required />
        </div>

        <div class="input-row two-cols">
          <div class="input-group">
            <label>Email <span class="required">*</span></label>
            <input type="email" v-model="personalInfo.email" placeholder="janedoe@gmail.com" class="form-input" required />
          </div>
          <div class="input-group">
            <label>Phone Number <span class="required">*</span></label>
            <input type="tel" v-model="personalInfo.phone" placeholder="(123) 456-7890" class="form-input" required />
          </div>
        </div>

        <div class="input-group">
          <label>Location <span class="required">*</span></label>
          <input type="text" v-model="personalInfo.location" placeholder="Town/City, State" class="form-input" required />
        </div>

        <div class="input-row two-cols">
          <div class="input-group">
            <label>Website Portfolio</label>
            <input type="url" v-model="personalInfo.portfolio" placeholder="Portfolio URL" class="form-input" />
          </div>
          <div class="input-group">
            <label>LinkedIn</label>
            <input type="url" v-model="personalInfo.linkedin" placeholder="LinkedIn URL" class="form-input" />
          </div>
        </div>

        <div class="input-group">
          <label>Additional Link</label>
          <input type="url" v-model="personalInfo.link" placeholder="Additional URL (e.g., GitHub Profile)" class="form-input" />
        </div>

        <div class="form-actions">
          <button type="button" class="btn btn-cancel" @click="cancelEdit">Cancel</button>
          <button type="submit" class="btn btn-submit">Save & Display</button>
        </div>
      </form>

      <div v-else>
        <div class="display-header-actions-outside">
          <input type="checkbox" v-model="personalInfo.inUse" class="display-checkbox" title="Include/Exclude from Resume">
          <button class="action-btn edit-btn" @click="isEditing = true">✎</button>
        </div>

        <div class="display-mode-card" :class="{ 'is-not-included': !personalInfo.inUse }">
          <div class="display-content">
            <h4 class="person-name">{{ personalInfo.name }}</h4>

            <div class="contact-info">
              <span class="contact-item">{{ personalInfo.email }}</span>
              <span class="contact-item">{{ personalInfo.phone }}</span>
              <span class="contact-item">{{ personalInfo.location }}</span>
            </div>

            <div v-if="personalInfo.portfolio || personalInfo.linkedin || personalInfo.link" class="links-info">
              <a v-if="personalInfo.portfolio" :href="personalInfo.portfolio" target="_blank" class="link-item">Portfolio</a>
              <a v-if="personalInfo.linkedin" :href="personalInfo.linkedin" target="_blank" class="link-item">LinkedIn</a>
              <a v-if="personalInfo.link" :href="personalInfo.link" target="_blank" class="link-item">Additional Link</a>
            </div>
          </div>

          <div v-if="!personalInfo.inUse" class="not-included-overlay">EXCLUDED</div>
        </div>
      </div>

    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const personalInfo = ref({
  name: '',
  email: '',
  phone: '',
  portfolio: '',
  linkedin: '',
  location: '',
  link: '',
  inUse: true
})

const isEditing = ref(true) // Start in edit mode if empty

function handleSubmit() {
  if (!personalInfo.value.name || !personalInfo.value.email || !personalInfo.value.phone || !personalInfo.value.location) {
    alert("Please fill out all required fields (Name, Email, Phone Number, and Location).");
    return;
  }

  isEditing.value = false
  console.log("Personal info saved:", personalInfo.value)
}

function cancelEdit() {
  if (personalInfo.value.name.trim() === '' && personalInfo.value.email.trim() === '') {
    return
  }
  isEditing.value = false
}
</script>

<<<<<<< HEAD
=======
<template>
  <div class="personal-info-card">
    <h2 class="card-title">Personal Information</h2>

    <div class="grid-container">
      <div class="form-group">
        <label for="name">Name</label>
        <input id="name" v-model="personalInfo.name" placeholder="Full Name" />
      </div>

      <div class="form-group">
        <label for="email">Email</label>
        <input id="email" type="email" v-model="personalInfo.email" placeholder="janedoe@gmail.com" />
      </div>

      <div class="form-group">
        <label for="phone">Phone Number</label>
        <input id="phone" v-model="personalInfo.phone" placeholder="(123) 456-7890" />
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

>>>>>>> 8fca08d (finished education info section)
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
  margin-bottom: 20px;
  margin-right: 20px;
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

/*
|----------------------------------------------------------
| ITEM CARD STYLES (Matching ExperienceElement.vue)
|----------------------------------------------------------
*/
.personal-info-item-card {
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

.required {
  color: #dc3545;
  font-weight: bold;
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

.input-row {
  display: grid;
  gap: 10px;
  margin-bottom: 10px;
}

.two-cols {
  grid-template-columns: 1fr 1fr;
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

.person-name {
  font-size: 1.3em;
  font-weight: 600;
  color: #343a40;
  margin: 0 0 8px 0;
}

.contact-info {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  font-size: 0.9em;
  color: #495057;
  margin-bottom: 8px;
}

.contact-item {
  position: relative;
}

.contact-item:not(:last-child)::after {
  content: '|';
  position: absolute;
  right: -7px;
  color: #adb5bd;
}

.links-info {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  font-size: 0.9em;
}

.link-item {
  color: #4A90E2;
  text-decoration: none;
  transition: color 0.15s;
}

.link-item:hover {
  color: #357ABD;
  text-decoration: underline;
}

.link-item:not(:last-child)::after {
  content: '|';
  color: #adb5bd;
  margin-left: 12px;
}
</style>