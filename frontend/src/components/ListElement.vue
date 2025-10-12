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

    <div v-else class="display-mode-card">
      <div class="display-header-actions">
        <button class="action-btn edit-btn" @click="isEditing = true">✎</button>
        <button class="action-btn delete-btn-display" @click="handleDelete" title="Delete Item">🗑️</button>
      </div>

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
});

const elementData = ref({
  categoryName: props.categoryName,
  items: props.items,
});

const isEditing = ref(props.categoryName.trim() === '' || props.items.trim() === '');

function handleSubmit() {
  if (!elementData.value.categoryName || !elementData.value.items) {
    alert("Please fill out both fields.");
    return;
  }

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
| BASE CONTAINER STYLES
|----------------------------------------------------------
*/
.list-element-container {
  margin-bottom: 25px;
  padding: 0;
  border: none;
}

.element-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;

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
| DISPLAY MODE STYLES (NEW - Matching ExperienceElement)
|----------------------------------------------------------
*/
.display-mode-card {
  border: 1px solid #ced4da;
  border-radius: 6px;
  background-color: #ffffff;
  position: relative;
  box-shadow: 0 1px 4px rgba(0, 0, 0, 0.05);

  /* Added subtle shadow */
}

/* Actions matching ExperienceElement */
.display-header-actions {
  position: absolute;
  top: 10px;
  right: 10px;
  display: flex;
  gap: 8px;
  align-items: center;

}

.action-btn {
  background: none;
  border: none;
  color: #6c757d;
  cursor: pointer;
  font-size: 0.9em;
  transition: color 0.15s;
}

.edit-btn:hover {
  color: #007bff;
}

.delete-btn-display:hover {
  color: #dc3545;
}

/* Content Styling */
.display-content {
  /* Padding-top removed since actions are absolutely positioned */
  padding-top: 5px;
  margin-right: 35px;

}


.category-name {
  color: #495057;
  font-size: 0.95em;
  line-height: 1.4;
  font-weight: 600;

}

.skill-input-container {
  /* Retained styling for the list itself, but moved inside display-content */
  border-radius: 4px;
  padding: 10px 15px;
  width: 100%;
  background-color: #ffffff;
  display: flex;
  align-items: center;
  transition: border-color 0.2s ease;
}

.skill-string {
  color: #495057;
  font-size: 0.95em;
  line-height: 1.4;
}

.no-items-message {
  color: #adb5bd;
  font-style: italic;
  font-size: 0.95em;
}
</style>