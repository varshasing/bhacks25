<template>
  <div class="component-card">
    <div class="card-header">
      <div class="card-title">{{ title }}</div>
    </div>

    <div class="personal-info-item-card">

      <form v-if="isEditing" @submit.prevent="handleSubmit" class="input-form-container">
        <h3 class="form-title">Edit Personal Information</h3>

        <div class="input-group">
          <label>Name <span class="required">*</span></label>
          <input type="text" v-model="localPersonalDetails.name" placeholder="Full Name" class="form-input" required />
        </div>

        <div class="input-row two-cols">
          <div class="input-group">
            <label>Email <span class="required">*</span></label>
            <input type="email" v-model="localPersonalDetails.email" placeholder="janedoe@gmail.com" class="form-input" required />
          </div>
          <div class="input-group">
            <label>Phone Number <span class="required">*</span></label>
            <input type="tel" v-model="localPersonalDetails.phone" placeholder="(123) 456-7890" class="form-input" required />
          </div>
        </div>

        <div class="input-group">
          <label>Location <span class="required">*</span></label>
          <input type="text" v-model="localPersonalDetails.location" placeholder="Town/City, State" class="form-input" required />
        </div>

        <div class="input-row two-cols">
          <div class="input-group">
            <label>Website</label>
            <input type="text" v-model="localPersonalDetails.website" placeholder="https://yourwebsite.com" class="form-input" />
          </div>
          <div class="input-group">
            <label>LinkedIn</label>
            <input type="text" v-model="localPersonalDetails.linkedin" placeholder="https://linkedin.com/in/yourprofile" class="form-input" />
          </div>
        </div>

        <div class="input-group">
          <label>Additional Link</label>
          <input type="text" v-model="localPersonalDetails.link" placeholder="https://github.com/yourusername" class="form-input" />
        </div>

        <div class="form-actions">
          <button type="button" class="btn btn-cancel" @click="cancelEdit">Cancel</button>
          <button type="submit" class="btn btn-submit" :disabled="isSubmitting">
            <span v-if="isSubmitting" class="loading-spinner"></span>
            Save & Display
          </button>
        </div>
        <div v-if="submitError" class="error-message">{{ submitError }}</div>
      </form>

      <div v-else>
        <div class="display-header-actions-outside">
          <input type="checkbox" v-model="localPersonalDetails.inUse" class="display-checkbox" title="Include/Exclude from Resume">
          <button class="action-btn edit-btn" @click="isEditing = true">✎</button>
        </div>

        <div class="display-mode-card" :class="{ 'is-not-included': !localPersonalDetails.inUse }">
          <div class="display-content">
            <h4 class="person-name">{{ localPersonalDetails.name }}</h4>

            <div class="contact-info">
              <span class="contact-item">{{ localPersonalDetails.email }}</span>
              <span class="contact-item">{{ localPersonalDetails.phone }}</span>
              <span class="contact-item">{{ localPersonalDetails.location }}</span>
            </div>

            <div v-if="hasLinks" class="links-info">
              <a v-if="localPersonalDetails.website" :href="localPersonalDetails.website" target="_blank" class="link-item">Website</a>
              <a v-if="localPersonalDetails.linkedin" :href="localPersonalDetails.linkedin" target="_blank" class="link-item">LinkedIn</a>
              <a v-if="localPersonalDetails.link" :href="localPersonalDetails.link" target="_blank" class="link-item">Additional Link</a>
            </div>
          </div>

          <div v-if="!localPersonalDetails.inUse" class="not-included-overlay">EXCLUDED</div>
        </div>
      </div>

    </div>
  </div>
</template>

<script setup>
import { ref, computed, watch } from 'vue'
import axios from 'axios'

// Define props according to the schema
const props = defineProps({
  modelValue: {
    type: Object,
    default: () => ({
      name: '',
      phone: '',
      email: '',
      location: '',
      linkedin: '',
      website: '',
      link: '',
      inUse: true
    })
  },
  title: {
    type: String,
    default: 'Personal Information'
  }
})

// Define emits
const emit = defineEmits(['update:modelValue'])

// Create a local copy of the personal details to work with
const localPersonalDetails = ref({ ...props.modelValue })
const isSubmitting = ref(false)
const submitError = ref(null)

// Watch for changes in props to update local state
watch(() => props.modelValue, (newVal) => {
  if (newVal) {
    localPersonalDetails.value = { ...newVal }
  }
}, { deep: true })

// Watch for changes in local state and emit them immediately for live updates
watch(localPersonalDetails, (newVal) => {
  emit('update:modelValue', { ...newVal })
}, { deep: true })

// Determine if this is a new record that should start in edit mode
const isEditing = ref(!localPersonalDetails.value.name)

// Computed property to check if there are any links to display
const hasLinks = computed(() => {
  return localPersonalDetails.value.website ||
         localPersonalDetails.value.linkedin ||
         localPersonalDetails.value.link
})

async function handleSubmit() {
  if (!localPersonalDetails.value.name ||
      !localPersonalDetails.value.email ||
      !localPersonalDetails.value.phone ||
      !localPersonalDetails.value.location) {
    alert("Please fill out all required fields (Name, Email, Phone Number, and Location).");
    return;
  }

  isSubmitting.value = true
  submitError.value = null

  try {
    // Save to API using axios directly
    await axios.put('/api/v1/personal', localPersonalDetails.value)

    isEditing.value = false
    // Emit the updated personal details to parent
    emit('update:modelValue', { ...localPersonalDetails.value })
    console.log("Personal info saved:", localPersonalDetails.value)
  } catch (error) {
    submitError.value = "Failed to save personal information. Please try again."
    console.error("API error:", error)
  } finally {
    isSubmitting.value = false
  }
}

function cancelEdit() {
  if (localPersonalDetails.value.name.trim() === '' &&
      localPersonalDetails.value.email.trim() === '') {
    // If it's a new record with no data, stay in edit mode
    return
  }

  // Reset to the prop value
  localPersonalDetails.value = { ...props.modelValue }
  isEditing.value = false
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

.btn-submit:disabled {
  background-color: #a5c0e0;
  cursor: not-allowed;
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

.error-message {
  color: #dc3545;
  font-size: 0.9em;
  margin-top: 10px;
}

.loading-spinner {
  display: inline-block;
  width: 15px;
  height: 15px;
  margin-right: 8px;
  border: 2px solid rgba(255,255,255,0.3);
  border-top-color: white;
  border-radius: 50%;
  animation: spin 1s ease-in-out infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}
</style>

