<template>
  <div class="list-element-container">

    <div v-if="isEditing" class="input-form-container">
      <h3 class="form-title">Edit List Element</h3>

      <div class="input-group">
        <label>Section Title (e.g., Languages):</label>
        <input type="text" v-model="elementData.categoryName" placeholder="Enter Category Name" class="form-input" />
      </div>

      <div class="input-group">
        <label>Items (Comma separated string):</label>
        <textarea v-model="elementData.items" placeholder="e.g., Go, Python, C++, SQL" class="form-textarea"></textarea>
      </div>

      <div class="form-actions">
        <button class="btn btn-cancel" @click="isEditing = false">Cancel</button>
        <button class="btn btn-submit" @click="handleSubmit">Save Changes</button>
      </div>
    </div>

    <div v-else>
      <div class="display-header-actions-outside">
        <input type="checkbox" v-model="elementData.inUse" class="display-checkbox" title="Include/Exclude from Resume">
        <button class="action-btn edit-btn" @click="isEditing = true">✎</button>
        <button class="action-btn delete-btn-display" @click="handleDelete" title="Delete Item">🗑️</button>
      </div>

      <div class="display-mode-card" :class="{ 'is-not-included': !elementData.inUse }">
        <div class="display-content">
          <div class="skill-input-container">
            <div class="display-header">
              <div class="category-name">{{ elementData.categoryName }}:</div>
            </div>
            <span v-if="elementData.items && elementData.items.length > 0" class="skill-string">
              {{ elementData.items }}
            </span>
            <span v-else class="no-items-message">
              No items defined for this category. Click ✎ to edit.
            </span>
          </div>
        </div>

        <div v-if="!elementData.inUse" class="not-included-overlay">EXCLUDED</div>
      </div>
    </div>

  </div>
</template>

<script setup>
import { ref, defineEmits } from 'vue';

const emit = defineEmits(['dataSubmit', 'deleteItem']);

const props = defineProps({
  categoryName: { type: String, required: true },
  items: { type: String, required: true },
  id: { type: Number, required: true },
  inUse: { type: Boolean, default: true },
});

// 🛑 FIX: Initialize elementData with the inUse prop 🛑
const elementData = ref({
  categoryName: props.categoryName,
  items: props.items,
  inUse: props.inUse,
});

const isEditing = ref(props.categoryName.trim() === '' || props.items.trim() === '');

function handleSubmit() {
  if (!elementData.value.categoryName || !elementData.value.items) {
    alert("Please fill out both fields.");
    return;
  }

  // The 'elementData' object now includes 'inUse' and is emitted
  emit('dataSubmit', elementData.value);
  isEditing.value = false;
  console.log(`List item ${props.id} data submitted and displayed.`);
}

function handleDelete() {
  if (confirm('Are you sure you want to delete this list item?')) {
    emit('deleteItem', props.id);
  }
}
</script>

<style scoped>
/*
|----------------------------------------------------------
| BASE CONTAINER STYLES (Matching ExperienceElement.vue)
|----------------------------------------------------------
*/
.list-element-container {
  padding: 15px;
  position: relative;
  padding-right: 15px;
  border: none;
}


/*
|----------------------------------------------------------
| EDIT FORM STYLES (Existing)
|----------------------------------------------------------
*/
.input-form-container {
  border: 1px solid #cceeff;
  border-radius: 6px;
  padding: 20px;
  background-color: #f8fcff;
  margin: -15px;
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


/*
|----------------------------------------------------------
| OUTSIDE ACTION ICONS (Copied from ExperienceElement.vue)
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
/* 🛑 NEW: Checkbox style 🛑 */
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
| DISPLAY MODE CARD (Copied from ExperienceElement.vue)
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
/* 🛑 NEW: Overlay/Excluded status styles 🛑 */
.is-not-included {
    opacity: 0.6; /* Dim the card slightly */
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
    pointer-events: none; /* Allows clicks to pass through to the checkbox/buttons */
    opacity: 0.9;
}


/* Content Styling (Existing) */
.display-content {
  padding-top: 5px;
}

.category-name {
  display: block;
  color: #343a40;
  font-size: 1.1em;
  font-weight: 600;
  margin: 0;
  margin-bottom: 5px;
}

.skill-input-container {
  border: none;
  padding: 0;
  width: 100%;
  display: block;
  background-color: transparent;
}

.skill-string {
  color: #495057;
  font-size: 0.95em;
  line-height: 1.4;
  display: block;
}

.no-items-message {
  color: #adb5bd;
  font-style: italic;
  font-size: 0.95em;
}
</style>