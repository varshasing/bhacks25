<template>
  <div class="list-element" :class="{ 'is-excluded': !itemData.inUse }">
    <!-- Edit Form -->
    <form v-if="editing" @submit.prevent="handleSubmit" class="edit-form">
      <div class="form-group">
        <label for="category">Category Name:</label>
        <input
          type="text"
          id="category"
          v-model="itemData.categoryName"
          class="form-input"
          placeholder="e.g., Programming Languages, Technical Skills"
          required
        />
      </div>

      <div class="form-group">
        <label for="items">Items (comma-separated):</label>
        <textarea
          id="items"
          v-model="itemData.items"
          class="form-textarea"
          placeholder="e.g., Python, JavaScript, React, Node.js"
          rows="3"
        ></textarea>
      </div>

      <div class="form-actions">
        <button type="button" class="btn btn-cancel" @click="cancelEdit">Cancel</button>
        <button type="submit" class="btn btn-submit">Save</button>
      </div>
    </form>

    <!-- Display View -->
    <div v-else class="display-view">
      <div class="display-header-actions-outside">
        <input type="checkbox" :checked="itemData.inUse" @change="toggleInclusion" class="display-checkbox" title="Include/Exclude item">
        <button @click="toggleEdit" class="action-btn edit-btn" title="Edit item">✎</button>
        <button @click="handleDelete" class="action-btn delete-btn-display" title="Delete item">🗑️</button>
      </div>

      <div class="content-display">
        <h3 class="category-name">{{ itemData.categoryName }}</h3>

        <div v-if="getFormattedItems().length > 0" class="items-display">
          <span v-for="(item, index) in getFormattedItems()" :key="index" class="item-pill">
            {{ item }}
          </span>
        </div>
        <div v-else class="no-items">No items added</div>
      </div>

      <div v-if="!itemData.inUse" class="excluded-overlay">EXCLUDED</div>
    </div>
  </div>
</template>

<script setup>
import { ref, defineEmits, defineProps, watch } from 'vue';
import axios from 'axios';

const emit = defineEmits(['dataSubmit', 'deleteItem']);

// Include id in props and ensure it's properly used
const props = defineProps({
  id: {
    type: [String, Number],
    required: true
  },
  categoryName: { type: String, default: '' },
  items: { type: String, default: '' },
  inUse: { type: Boolean, default: true },
  isEditing: { type: Boolean, default: false },
  // Add sectionId for API calls
  sectionId: { type: String, default: '' }
});

// --- LOCAL REACTIVE STATE ---
const itemData = ref({
  id: props.id,
  categoryName: props.categoryName,
  items: props.items,
  inUse: props.inUse,
  isEditing: props.isEditing,
});

// Watch for prop changes to update local state
watch(() => props.inUse, (newVal) => {
  itemData.value.inUse = newVal;
});

// State for tracking if this is a newly created element
const isNewElement = ref(props.categoryName === '' && props.items === '');
const isInitialEdit = ref(isNewElement.value);
const editing = ref(props.isEditing || isNewElement.value);

// --- METHODS ---
async function handleSubmit() {
  if (itemData.value.categoryName.trim() === '') {
    alert('Please enter a category name.');
    return;
  }

  try {
    // Create API-ready data object
    const apiData = {
      id: props.id,
      type: 'List',
      categoryName: itemData.value.categoryName,
      items: itemData.value.items,
      inUse: itemData.value.inUse
    };

    // Make API call if we have a section ID
    if (props.sectionId) {
      console.log(`Updating list element ${props.id} in section ${props.sectionId}`, apiData);
      const response = await axios.put(
        `/api/v1/section/${props.sectionId}/element/${props.id}`,
        apiData
      );
      console.log('Element updated via API:', response.data);
    }

    // Update local state
    editing.value = false;
    isInitialEdit.value = false;

    // Create the UI element data object
    const uiData = {
      id: props.id,
      sectionType: 'ListElement',
      categoryName: itemData.value.categoryName,
      items: itemData.value.items,
      inUse: itemData.value.inUse,
      isEditing: false,
      sectionId: props.sectionId // Preserve section ID for future API calls
    };

    // Emit the updated data to parent component
    emit('dataSubmit', uiData);
  } catch (error) {
    console.error("Error saving element:", error);
    alert("Failed to save element. Please try again.");
  }
}

function toggleEdit() {
  editing.value = !editing.value;
}

async function toggleInclusion() {
  const newIncludeState = !itemData.value.inUse;

  try {
    // Create API-ready data object with updated inUse state
    const apiData = {
      id: props.id,
      type: 'List',
      categoryName: itemData.value.categoryName,
      items: itemData.value.items,
      inUse: newIncludeState
    };

    // Make API call if we have a section ID
    if (props.sectionId) {
      const response = await axios.put(
        `/api/v1/section/${props.sectionId}/element/${props.id}`,
        apiData
      );
      console.log('Element inclusion updated via API:', response.data);
    }

    // Update local state after API success
    itemData.value.inUse = newIncludeState;

    // Create the UI element data object
    const uiData = {
      id: props.id,
      sectionType: 'ListElement',
      categoryName: itemData.value.categoryName,
      items: itemData.value.items,
      inUse: newIncludeState,
      isEditing: false
    };

    // Emit the updated data to parent component
    emit('dataSubmit', uiData);
  } catch (error) {
    console.error("Error updating element inclusion state:", error);
    alert("Failed to update inclusion state. Please try again.");
  }
}

async function handleDelete() {
  if (confirm('Are you sure you want to delete this item?')) {
    try {
      // Call API if we have a section ID
      if (props.sectionId) {
        console.log(`Deleting element ${props.id} from section ${props.sectionId}`);
        await axios.delete(`/api/v1/section/${props.sectionId}/element/${props.id}`);
        console.log('Element deleted via API');
      } else {
        console.warn('No section ID available, cannot delete element from API');
      }

      // Notify parent component of deletion
      emit('deleteItem', props.id);
    } catch (error) {
      console.error("Error deleting element:", error);
      alert("Failed to delete element. Please try again.");
    }
  }
}

function cancelEdit() {
  // If this is a new unsaved element, delete it
  if (isNewElement.value && isInitialEdit.value) {
    emit('deleteItem', props.id);
    return;
  }

  // Reset to original values
  itemData.value = {
    id: props.id,
    categoryName: props.categoryName,
    items: props.items,
    inUse: props.inUse
  };
  editing.value = false;
}

// Format items for display
function getFormattedItems() {
  if (!itemData.value.items) return [];

  return itemData.value.items
    .split(',')
    .map(item => item.trim())
    .filter(item => item !== '');
}

// Watch for local changes and emit to parent for live preview
watch(itemData, (newVal) => {
  const uiData = {
    id: newVal.id || props.id,
    sectionId: props.sectionId,
    sectionType: 'ListElement',
    categoryName: newVal.categoryName,
    items: newVal.items,
    inUse: newVal.inUse,
    isEditing: editing.value
  };
  emit('dataSubmit', uiData);
}, { deep: true });
</script>

<style scoped>
.list-element {
    margin-right: 20px;
  position: relative;
  border: 1px solid #e0e0e0;
  border-radius: 6px;
  padding: 15px;
  margin-bottom: 15px;
  background-color: #ffffff;
}

.is-excluded {
  opacity: 0.6;
}

.excluded-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(255, 255, 255, 0.7);
  display: flex;
  align-items: center;
  justify-content: center;
  color: #dc3545;
  font-weight: bold;
  font-size: 1.2em;
  border-radius: 6px;
}

/* Edit Form Styles */
.edit-form {
  padding: 20px;
  background-color: #f8fcff;
  margin: -15px;
  border: 1px solid #cceeff;
  border-radius: 6px;
}

.form-group {
  margin-bottom: 15px;
}

label {
  display: block;
  font-weight: 500;
  margin-bottom: 5px;
  color: #444;
  font-size: 0.9em;
}

.form-input, .form-textarea {
  width: 100%;
  padding: 8px 10px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 0.9em;
}

.form-textarea {
  resize: vertical;
  min-height: 80px;
}

.form-input:focus, .form-textarea:focus {
  border-color: #4A90E2;
  outline: none;
  box-shadow: 0 0 0 2px rgba(74, 144, 226, 0.2);
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  margin-top: 15px;
}

.btn {
  padding: 8px 15px;
  border-radius: 4px;
  font-size: 0.9em;
  cursor: pointer;
  transition: background-color 0.2s;
  border: none;
}

.btn-cancel {
  background-color: #f8f9fa;
  color: #495057;
  border: 1px solid #ced4da;
}

.btn-cancel:hover {
  background-color: #e9ecef;
}

.btn-submit {
  background-color: #4A90E2;
  color: white;
}

.btn-submit:hover {
  background-color: #357ABD;
}

/* Display View Styles */
.display-view {
  position: relative;
}

.display-header-actions-outside {
  position: absolute;
  right: -45px;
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

.element-actions {
  position: absolute;
  top: -8px;
  right: -8px;
  display: flex;
  gap: 5px;
}

.action-btn {
  background-color: #f8f9fa;
  border: 1px solid #ddd;
  width: 28px;
  height: 28px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  font-size: 0.85em;
  transition: all 0.2s;
}

.edit-btn:hover {
  background-color: #e9ecef;
  color: #007bff;
}

.delete-btn {
  color: #dc3545;
}

.delete-btn-display {
  background: none;
  border: none;
  color: #adb5bd;
  font-size: 1.1em;
  cursor: pointer;
  padding: 5px;
}

.delete-btn-display:hover {
  color: #dc3545;
}

.content-display {
  padding-right: 40px;
}

.category-name {
  font-size: 1.1em;
  font-weight: 600;
  margin: 0 0 10px 0;
  color: #343a40;
}

.items-display {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}

.item-pill {
  background-color: #f1f3f5;
  padding: 4px 10px;
  border-radius: 20px;
  font-size: 0.85em;
  color: #495057;
}

.no-items {
  font-style: italic;
  font-size: 0.9em;
  color: #6c757d;
}
</style>
