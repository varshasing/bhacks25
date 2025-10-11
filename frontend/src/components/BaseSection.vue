<script setup>
import { ref } from 'vue';
import ListElement from './ListElement.vue';

// Reactive array to hold our 'element' items.
// When we add items to this, our component will dynamically grow.
const components = { ListElement };
const elementItems = ref([]);

const isFormOpen = ref(false);
const newElement = ref({
  categoryName: '',
  items: '',
});

const props = defineProps({
  name: {
    type: String,
    required: true
  },
  items: {
    type: String,
  },
  id: {
    type: Number,
  },
  element: {
    type: Object,
  }
});

function openForm() {
  newElement.value = { categoryName: '', items: '' }; // Reset form
  isFormOpen.value = true;
}

function submitElement() {
  if (!newElement.value.categoryName || !newElement.value.items) {
    alert("Please fill out both fields.");
    return;
  }
  elementItems.value.push(
    {
      type: "ListElement",
      id: Date.now(), // Use Date.now() for unique ID
      categoryName: newElement.value.categoryName, // ⬅️ Get user input
      items: newElement.value.items,               // ⬅️ Get user input
    });
  isFormOpen.value = false;
}

function cancelForm() {
  isFormOpen.value = false;
}

// Note: The original addElement function now just calls openForm
function addElement() {
  openForm();
};

</script>

<template>
  <div class="component-card">
    <div class="card-header">
      <div class="card-title">{{props.name}}</div>
      <button class="add-button" @click="addElement">
        <span class="icon">+</span> Add Element
      </button>
    </div>

    <div v-if="isFormOpen" class="input-form-container">
      <h3 class="form-title">Define New Skill Section</h3>

      <div class="input-group">
        <label>Section Title (e.g., Languages):</label>
        <input type="text" v-model="newElement.categoryName" placeholder="Enter Category Name" class="form-input" />
      </div>

      <div class="input-group">
        <label>Items (Comma separated string):</label>
        <textarea v-model="newElement.items" placeholder="e.g., Go, Python, C++, SQL" class="form-textarea"></textarea>
      </div>

      <div class="form-actions">
        <button class="btn btn-cancel" @click="cancelForm">Cancel</button>
        <button class="btn btn-submit" @click="submitElement">Save Element</button>
      </div>
    </div>
    <div v-if="elementItems.length === 0 && !isFormOpen" class="no-element-message">
      Click "Add Element" to get started!
    </div>
    <div v-else class="element-list-wrapper">
      <div v-for="item in elementItems" :key="item.id">
        <component :is="components[item.type]" :categoryName="item.categoryName" :items="item.items" :id="item.id" />
      </div>
    </div>
  </div>
</template>

<style scoped>
.component-card {
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  margin-top: 0;
  margin-left: 20px;
  margin-right: 20px;
  padding: 15px;

  background-color: #fff;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
  /* Space between header and content */
}

.card-title {
  /* Adjust as needed */
  color: #333;
  font-size: 1.3em;
}

.add-button {
  background-color: #ffffff;
  color: #555;
  border: 1.5px solid #ddd;
  border-radius: 5px;
  padding: 8px 15px;
  font-size: 0.95em;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 5px;
  /* Space between icon and text */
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

/* ---------------------------------------------------- */
/* 💡 NEW FORM STYLES (Pretty and Clean) 💡              */
/* ---------------------------------------------------- */
.input-form-container {
  border: 1px solid #cceeff;
  border-radius: 6px;
  padding: 20px;
  background-color: #f8fcff;
  animation: fadeIn 0.3s ease-out;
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

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(-10px);
  }

  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>
