<script setup>
import { ref } from 'vue';

// 💡 PROPS: Defines the schema required for the component 💡
const props = defineProps({
  // Note: We expect the parent to pass the full schema object
  initialData: {
    type: Object,
    required: true,
    default: () => ({
      id: Date.now(),
      title: '',
      startDate: '',
      endDate: 'Present',
      descriptions: [''], // Initialize with one empty bullet point
      link: '',
      inUse: true,
    }),
  }
});
// Use a deep reactive object to hold and update all data fields.
const itemData = ref(props.initialData);

// --- Bullet Point Management Logic ---

// Function to add a new empty bullet point to the descriptions array
function addBulletPoint() {
  itemData.value.descriptions.push('');
}

// Function to remove a bullet point by its index
function removeBulletPoint(index) {
  if (itemData.value.descriptions.length > 1) {
    itemData.value.descriptions.splice(index, 1);
  }
}

// NOTE: In a real application, you would use 'defineEmits'
// to notify the parent whenever 'itemData' changes (e.g., @update:data).
</script>

<template>
  <div class="project-item-card">

    <div class="input-row two-cols">
      <input type="text" v-model="itemData.title" placeholder="Company Name" class="form-input" />
      <input type="text" v-model="itemData.jobTitle" placeholder="Job Title" class="form-input" />
    </div>

    <div class="input-row four-cols">
      <input type="text" v-model="itemData.cityState" placeholder="City, State" class="form-input" />

      <input type="text" v-model="itemData.startDate" placeholder="Jan 2023" class="form-input" />

      <input type="text" v-model="itemData.endDate" placeholder="Present" class="form-input" />

      <button class="delete-btn" title="Delete Item">
        <span class="icon">🗑️</span>
      </button>
    </div>

    <div class="descriptions-container">
      <div v-for="(desc, index) in itemData.descriptions" :key="index" class="bullet-row">
        <textarea v-model="itemData.descriptions[index]" :placeholder="`Bullet point ${index + 1}`"
          class="bullet-textarea" rows="1"></textarea>

        <button class="remove-bullet-btn" @click="removeBulletPoint(index)" title="Remove bullet">
          &times;
        </button>
      </div>

      <button class="add-bullet-btn" @click="addBulletPoint">
        <span class="icon">+</span> Add bullet point
      </button>

      <div class="tool-icons">
        <span title="External Tool">🌐</span>
      </div>
    </div>
  </div>
</template>

<style scoped>
.project-item-card {
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  padding: 20px;
  background-color: #fff;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
  margin-bottom: 20px;
}

.input-row {
  display: flex;
  gap: 10px;
  margin-bottom: 10px;
}

/* Specific grid layouts for rows */
.two-cols {
  grid-template-columns: 1fr 1fr;
}

.four-cols {
  /* 1fr for City/State, 1fr for Month, fixed width for 'Present' and Delete */
  grid-template-columns: 2fr 1.5fr 1fr auto;
}

/* Inputs and Textareas */
.form-input {
  width: 100%;
  padding: 8px 10px;
  border: 1px solid #ced4da;
  border-radius: 4px;
  box-sizing: border-box;
  font-size: 0.9em;
}

.form-input::placeholder,
.bullet-textarea::placeholder {
  color: #adb5bd;
}

/* Bullet Point Container */
.descriptions-container {
  border: 1px solid #ced4da;
  border-radius: 4px;
  padding: 10px;
  margin-top: 15px;
  position: relative;
}

.bullet-row {
  display: flex;
  align-items: flex-start;
  margin-bottom: 5px;
}

.bullet-textarea {
  flex-grow: 1;
  border: none;
  resize: none;
  padding: 5px 0;
  padding-left: 10px;
  font-size: 0.9em;
  line-height: 1.4;
  /* Use a bullet point appearance without actual list structure */
  content: '• ';
}

.bullet-textarea::before {
  content: '• ';
}

.remove-bullet-btn {
  background: none;
  border: none;
  color: #adb5bd;
  font-size: 1.2em;
  cursor: pointer;
  padding: 5px;
  margin-left: 5px;
}

.add-bullet-btn {
  background: none;
  border: none;
  color: #343a40;
  font-weight: 500;
  font-size: 0.9em;
  padding: 5px 0;
  cursor: pointer;
  margin-top: 5px;
  display: flex;
  align-items: center;
  gap: 5px;
}

.delete-btn {
  background: none;
  border: none;
  color: #dc3545;
  cursor: pointer;
  font-size: 1.1em;
  padding: 8px;
}

.tool-icons {
  position: absolute;
  bottom: 5px;
  right: 5px;
  color: #6c757d;
}
</style>