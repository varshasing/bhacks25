<script setup>
import { ref, computed, onMounted, useSlots, watch } from 'vue';
import axios from 'axios';
import ListElement from './ListElement.vue';
import ExperienceElement from './ExperienceElement.vue';
import EducationInfo from './sections/EducationInfo.vue';

// Define the possible section types
const SECTION_TYPES = {
  LIST: 'ListElement',
  EXPERIENCE: 'ExperienceElement',
  EDUCATION: 'EducationElement'
};

// Props definition
const props = defineProps({
  name: {
    type: String,
    required: true
  },
  sectionType: {
    type: String,
  },
  elements: {
    type: Array,
    default: () => ([])
  },
  inUse: {
    type: Boolean,
    default: true
  },
  id: {  // Make sure we have this prop
    type: String,
    required: true,
    validator: function(value) {
      if (!value) {
        console.error('[BaseSection] Invalid ID prop:', value);
        return false;
      }
      return true;
    }
  },
  // Props for handling custom elements
  allowAdd: {
    type: Boolean,
    default: false
  },
  addButtonText: {
    type: String,
    default: "Add Element"
  }
});

// Define emits
const emit = defineEmits(['add', 'update:elements', 'delete']);

// Slots to check if we have a custom element template
const slots = useSlots();

// State
const elementItems = ref([]);


// Computed to determine which element name to display
const elementName = computed(() => {
  if (props.sectionType === SECTION_TYPES.EXPERIENCE) return 'Experience';
  if (props.sectionType === SECTION_TYPES.EDUCATION) return 'Education';
  return 'Element';
});

// Using the element slot

// State for section metadata editing
const isEditing = ref(false);
const sectionName = ref(props.name);
const isIncluded = ref(props.inUse);
const isUpdating = ref(false);
const updateError = ref(null);

// Function to toggle edit mode
function toggleEdit() {
  isEditing.value = !isEditing.value;
  if (isEditing.value) {
    // Reset to original values when entering edit mode
    sectionName.value = props.name;
  }
}

// Function to handle cancellation of editing
function cancelEdit() {
  isEditing.value = false;
  // Reset to original values
  sectionName.value = props.name;
  isIncluded.value = props.inUse;
}

// Function to save section metadata changes
async function saveSection() {
  if (!sectionName.value.trim()) {
    alert("Section name cannot be empty");
    return;
  }

  isUpdating.value = true;
  updateError.value = null;

  try {
    // Create the section data to update
    const sectionData = {
      name: sectionName.value.trim(),
      inUse: isIncluded.value,
      // Include an empty elements object since the API expects it
      elements: {}
    };

    // Make the API call to update the section
    await axios.put(`/api/v1/section/${props.id}`, sectionData);

    isEditing.value = false;
    console.log(`Section "${sectionName.value}" updated successfully`);
  } catch (error) {
    updateError.value = "Failed to update section. Please try again.";
    console.error("Error updating section:", error);
  } finally {
    isUpdating.value = false;
  }
}

// Function to toggle the inclusion state
async function toggleInclusion() {
  isUpdating.value = true;
  updateError.value = null;

  try {
    const newState = !isIncluded.value;

    // Create the section data to update
    const sectionData = {
      name: props.name,
      inUse: newState,
      elements: {}
    };

    // Make the API call to update the section
    await axios.put(`/api/v1/section/${props.id}`, sectionData);

    // Update local state only after API call succeeds
    isIncluded.value = newState;
    console.log(`Section "${props.name}" inclusion set to ${newState}`);
  } catch (error) {
    updateError.value = "Failed to update section. Please try again.";
    console.error("Error toggling section inclusion:", error);
  } finally {
    isUpdating.value = false;
  }
}

// Function to delete the section
async function deleteSection() {
  if (!confirm(`Are you sure you want to delete the "${sectionName.value}" section?`)) {
    return;
  }

  isUpdating.value = true;
  updateError.value = null;

  try {
    // Make the API call to delete the section
    await axios.delete(`/api/v1/section/${props.id}`);

    // Emit an event to notify parent component that section was deleted
    emit('delete', props.id);

    console.log(`Section "${sectionName.value}" deleted successfully`);
  } catch (error) {
    updateError.value = "Failed to delete section. Please try again.";
    console.error("Error deleting section:", error);
    isUpdating.value = false;
  }
}

onMounted(() => {
  console.log(`[BaseSection] Mounted with ID: ${props.id}, type: ${props.sectionType}, name: ${props.name}`);

  // Check if ID is valid
  if (!props.id) {
    console.error('[BaseSection] Missing or invalid ID prop');
  }

  if (props.elements && props.elements.length > 0) {
    // Copy the array contents and ensure all elements have valid IDs
    elementItems.value = props.elements.map(element => ({
      ...element,
      id: element.id || `temp-${Date.now()}-${Math.random().toString(36).substr(2, 9)}`,
      sectionId: props.id
    }));
    console.log(`[BaseSection] Initialized with ${elementItems.value.length} elements`);
  }
});

async function addElement() {
  try {
    // First, validate section ID
    if (!props.id) {
      const errorMsg = '[BaseSection] Cannot create element: Section ID is missing';
      console.error(errorMsg, props);
      alert('Error: Cannot create element because section ID is missing.');
      return;
    }

    console.log(`[BaseSection] Creating element. Section type: ${props.sectionType}`);

    // Create new element object based on section type
    let newElement;
    let componentType;

    if (props.sectionType === SECTION_TYPES.EXPERIENCE || props.sectionType === 'ExperienceElement') {
      // Create an Experience Element
      newElement = {
        type: 'Experience',
        title: '',
        organization: '',
        location: '',
        start_date: '',
        end_date: '',
        descriptions: [''],
        inUse: true
      };
      componentType = 'ExperienceElement';
    } else if (props.sectionType === SECTION_TYPES.EDUCATION || props.sectionType === 'EducationElement') {
      // Create an Education Element
      newElement = {
        type: 'Education',
        school: '',
        degree: '',
        location: '',
        start_date: '',
        end_date: '',
        gpa: '',
        classes: '',
        inUse: true
      };
      componentType = 'EducationInfo'; // Use EducationInfo component
      console.log('[BaseSection] Creating EDUCATION element:', newElement);
    } else {
      // Create a List Element (default)
      newElement = {
        type: 'List',
        categoryName: '',
        items: '',
        inUse: true
      };
      componentType = 'ListElement';
      console.log('[BaseSection] Creating LIST element (default):', newElement);
    }

    console.log(`[BaseSection] Creating element in section: ${props.id}`, newElement);

    // Make API call to create the element
    let response;
    try {
      response = await axios.post(`/api/v1/section/${props.id}/element`, newElement);
      console.log('[BaseSection] Element created via API:', response.data);
    } catch (apiError) {
      console.error('[BaseSection] API error creating element:', apiError);
      // Show a more helpful error message
      const errorDetail = apiError.response?.data?.detail || apiError.message;
      alert(`Failed to create element: ${errorDetail}`);
      return;
    }

    const newElementFromApi = response.data;

    // Ensure the API returned an ID
    if (!newElementFromApi.id) {
      console.error('[BaseSection] API response missing element ID:', newElementFromApi);
      alert('Error: API response missing element ID');
      return;
    }

    // Transform the API response based on the element type
    let formattedElement;

    if (componentType === 'ExperienceElement') {
      formattedElement = {
        id: newElementFromApi.id,
        sectionType: 'ExperienceElement',
        organization: newElementFromApi.organization || '',
        title: newElementFromApi.title || '',
        location: newElementFromApi.location || '',
        startDate: newElementFromApi.start_date || '',
        endDate: newElementFromApi.end_date || '',
        descriptions: Array.isArray(newElementFromApi.descriptions) ? newElementFromApi.descriptions : [''],
        isEditing: true,
        inUse: newElementFromApi.inUse,
        sectionId: props.id
      };
    } else if (componentType === 'EducationInfo') {
      // Format for EducationInfo component
      formattedElement = {
        id: newElementFromApi.id,
        sectionType: 'EducationInfo',
        school: newElementFromApi.school || '',
        degree: newElementFromApi.degree || '',
        location: newElementFromApi.location || '',
        startDate: newElementFromApi.start_date || '',
        endDate: newElementFromApi.end_date || '',
        currentlyStudying: false,
        gpa: newElementFromApi.gpa || '',
        classes: newElementFromApi.classes || '',
        inUse: newElementFromApi.inUse !== false,
        sectionId: props.id,
        isEditing: true, // Start in editing mode so the form shows
        type: 'Education'
      };
      console.log('[BaseSection] Formatted EDUCATION element:', formattedElement);
    } else {
      formattedElement = {
        id: newElementFromApi.id,
        sectionType: 'ListElement',
        categoryName: newElementFromApi.categoryName || '',
        items: newElementFromApi.items || '',
        isEditing: true,
        inUse: newElementFromApi.inUse,
        sectionId: props.id
      };
    }

    console.log('[BaseSection] Formatted element added to UI:', formattedElement);

    // Add the new element to the UI
    elementItems.value.push(formattedElement);

  } catch (error) {
    console.error('[BaseSection] Error creating element:', error);
    alert('Failed to create element. Please try again.');
  }
}


// Ensure handleDataSubmit preserves the section ID when updating elements
function handleDataSubmit(submittedData) {
  console.log("[BaseSection] Element data submitted:", submittedData);

  // Make sure we have an ID
  if (!submittedData.id && submittedData.id !== 0) {
    console.error("Missing ID in submitted data:", submittedData);
    return;
  }

  // Find the element in our array
  const index = elementItems.value.findIndex(item => String(item.id) === String(submittedData.id));

  if (index !== -1) {
    // Ensure the section ID is preserved
    submittedData.sectionId = props.id;

    // For education elements, ensure they have the right sectionType for ResumePreview
    if (props.sectionType === 'EducationElement' && submittedData.school !== undefined) {
      submittedData.sectionType = 'EducationElement';
    }

    // Update the element in the array
    elementItems.value[index] = { ...submittedData };
    console.log(`[BaseSection] Updated element at index ${index}:`, elementItems.value[index]);

    // Force Vue reactivity
    elementItems.value = [...elementItems.value];
  } else {
    console.warn(`Could not find element with ID ${submittedData.id} to update`);
    // Add the element if it doesn't exist
    submittedData.sectionId = props.id;
    if (props.sectionType === 'EducationElement' && submittedData.school !== undefined) {
      submittedData.sectionType = 'EducationElement';
    }
    elementItems.value.push({ ...submittedData });
    console.log(`[BaseSection] Added new element:`, submittedData);
  }

  // CRITICAL: Always emit the updated elements array to the parent for live preview
  console.log(`[BaseSection] Emitting updated elements for section ${props.id}:`, elementItems.value);
  emit('update:elements', [...elementItems.value]);
}

// Ensure handleDeleteItem calls the API before removing from local state
async function handleDeleteItem(idToDelete) {
  try {
    console.log(`Handling deletion of element ${idToDelete}`);

    // Find the element to get its section ID
    const elementToDelete = elementItems.value.find(item => String(item.id) === String(idToDelete));

    if (elementToDelete && props.id) {
      try {
        // Call the DELETE endpoint
        console.log(`Deleting element ${idToDelete} from section ${props.id}`);
        await axios.delete(`/api/v1/section/${props.id}/element/${idToDelete}`);
        console.log(`Element ${idToDelete} deleted from API`);
      } catch (apiError) {
        console.error(`API error deleting element ${idToDelete}:`, apiError);
        // Continue with local deletion even if API fails
      }
    } else {
      console.warn(`Missing information for API deletion: elementToDelete=${!!elementToDelete}, section ID=${props.id}`);
    }

    // Remove from local state
    const initialLength = elementItems.value.length;
    elementItems.value = elementItems.value.filter(item => String(item.id) !== String(idToDelete));

    if (elementItems.value.length < initialLength) {
      console.log(`Element with ID ${idToDelete} removed from local state`);
      emit('update:elements', elementItems.value);
    } else {
      console.warn(`Could not find element with ID ${idToDelete} to delete`);
    }
  } catch (error) {
    console.error(`Error in deletion process:`, error);
  }
}
</script>

<template>
  <div class="component-card" :class="{ 'is-excluded': !isIncluded }">
    <div class="card-header">
      <div class="section-header-content">
        <div class="section-title-with-controls">
          <div v-if="!isEditing" class="inclusion-toggle">
            <button
              @click="toggleInclusion"
              class="toggle-btn"
              :class="{ excluded: !isIncluded }"
              :title="isIncluded ? 'Exclude from resume' : 'Include in resume'"
            >
              <span class="toggle-icon">{{ isIncluded ? '☑' : '☐' }}</span>
            </button>
          </div>

          <h3 class="section-title">{{ isEditing ? '' : sectionName }}</h3>

          <button v-if="!isEditing" @click="toggleEdit" class="edit-btn" title="Edit section name">
            <span>✎</span>
          </button>
        </div>

        <div class="section-controls">
          <button
            v-if="!isEditing"
            @click="addElement"
            class="add-button"
            :disabled="isUpdating"
          >
            <span class="icon">+</span>
            Add {{ elementName }}
          </button>

          <button
            v-if="!isEditing"
            @click="deleteSection"
            class="delete-button"
            :disabled="isUpdating"
            :title="`Delete ${sectionName} section`"
          >
            <span class="delete-icon">🗑️</span>
          </button>
        </div>
      </div>

      <!-- Section Edit Form -->
      <div v-if="isEditing" class="section-edit-form">
        <input
          v-model="sectionName"
          type="text"
          class="section-name-input"
          placeholder="Enter section name"
          @keyup.enter="saveSection"
        />
        <div class="edit-actions">
          <button @click="cancelEdit" class="btn cancel-btn" :disabled="isUpdating">
            Cancel
          </button>
          <button @click="saveSection" class="btn save-btn" :disabled="isUpdating">
            {{ isUpdating ? 'Saving...' : 'Save' }}
          </button>
        </div>
      </div>

      <div v-if="updateError" class="error-message">{{ updateError }}</div>
    </div>

    <div class="section-content" :class="{ 'content-excluded': !isIncluded }">
      <div v-if="elementItems.length === 0" class="no-element-message">
        <p>No {{ elementName.toLowerCase() }} entries yet.</p>
        <p>Click "Add {{ elementName }}" to get started.</p>
      </div>

      <div v-else class="element-list-wrapper">
        <!-- Education Elements -->
        <template v-if="props.sectionType === 'EducationElement'">
          <EducationInfo
            v-for="element in elementItems"
            :key="element.id"
            v-bind="element"
            @dataSubmit="handleDataSubmit"
            @deleteItem="handleDeleteItem"
          />
        </template>

        <!-- Experience Elements -->
        <template v-else-if="props.sectionType === 'ExperienceElement'">
          <ExperienceElement
            v-for="element in elementItems"
            :key="element.id"
            v-bind="element"
            @dataSubmit="handleDataSubmit"
            @deleteItem="handleDeleteItem"
          />
        </template>

        <!-- List Elements -->
        <template v-else>
          <ListElement
            v-for="element in elementItems"
            :key="element.id"
            v-bind="element"
            @dataSubmit="handleDataSubmit"
            @deleteItem="handleDeleteItem"
          />
        </template>
      </div>
    </div>
  </div>
</template>

<style scoped>
/* Base container */
.component-card {
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  margin: 0 20px 20px 20px;
  padding: 0;
  background-color: #fff;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
  overflow: hidden;
  transition: all 0.3s ease;
}

.is-excluded {
  border-color: #dee2e6;
  box-shadow: none;
}

.card-header {
  padding: 15px;
  border-bottom: 1px solid #e0e0e0;
  background-color: #ffffff;
}

.section-header-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 10px;
}

.section-title-with-controls {
  display: flex;
  align-items: center;
  gap: 10px;
}

.section-title {
  margin: 0;
  font-size: 1.2em;
  color: #333;
  font-weight: 600;
}

.inclusion-toggle {
  display: flex;
  align-items: center;
}

.toggle-btn {
  background: none;
  border: none;
  cursor: pointer;
  font-size: 1.3em;
  color: #28a745;
  padding: 0;
  line-height: 1;
  width: 24px;
  height: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s ease;
}

.toggle-btn:hover {
  color: #218838;
}

.toggle-btn.excluded {
  color: #adb5bd;
}

.toggle-btn.excluded:hover {
  color: #6c757d;
}

.toggle-icon {
  display: block;
}

.edit-btn {
  background: none;
  border: none;
  cursor: pointer;
  color: #6c757d;
  font-size: 0.9em;
  padding: 0;
  margin-left: 5px;
  width: 24px;
  height: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: color 0.15s ease;
}

.edit-btn:hover {
  color: #007bff;
}

.section-controls {
  display: flex;
  align-items: center;
  gap: 10px;
}

.add-button {
  background-color: #f8f9fa;
  color: #495057;
  border: 1px solid #ced4da;
  border-radius: 4px;
  padding: 6px 12px;
  font-size: 0.9em;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 5px;
  transition: all 0.2s ease;
}

.add-button:hover {
  background-color: #e9ecef;
  border-color: #adb5bd;
}

.add-button .icon {
  font-size: 1.1em;
  font-weight: bold;
}

.delete-button {
  background-color: transparent;
  color: #dc3545;
  border: none;
  border-radius: 4px;
  padding: 6px;
  font-size: 0.9em;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s ease;
  width: 32px;
  height: 32px;
}

.delete-button:hover {
  background-color: #f8d7da;
}

.delete-button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.delete-icon {
  font-size: 1.1em;
}

.exclusion-badge {
  font-size: 0.8em;
  background-color: #f8f9fa;
  color: #6c757d;
  padding: 2px 8px;
  border-radius: 12px;
  border: 1px solid #dee2e6;
  font-weight: 500;
  display: inline-flex;
  align-items: center;
  height: 24px;
}

/* Add styles for the section content */
.section-content {
  padding: 15px 0;
  position: relative;
  transition: all 0.3s ease;
}

.content-excluded {
  opacity: 0.6;
  position: relative;
}

.content-excluded::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(248, 249, 250, 0.2);
  pointer-events: none; /* Allow clicking through */
  z-index: 1;
}

.no-element-message {
  text-align: center;
  padding: 30px 20px;
  color: #6c757d;
  background-color: #fff;
  border-radius: 0 0 8px 8px;
}

.element-list-wrapper {
  padding: 15px;
}

/* Edit mode form styling */
.section-edit-form {
  display: flex;
  flex-direction: column;
  gap: 10px;
  padding: 5px;
}

.section-name-input {
  padding: 8px 12px;
  font-size: 1em;
  border: 1px solid #ced4da;
  border-radius: 4px;
  width: 100%;
}

.section-name-input:focus {
  border-color: #80bdff;
  outline: 0;
  box-shadow: 0 0 0 0.2rem rgba(0, 123, 255, 0.25);
}

.edit-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
}

.btn {
  padding: 6px 12px;
  border-radius: 4px;
  cursor: pointer;
  font-size: 0.9em;
  border: none;
  transition: all 0.15s ease;
}

.cancel-btn {
  background-color: #f8f9fa;
  color: #212529;
  border: 1px solid #ced4da;
}

.cancel-btn:hover {
  background-color: #e9ecef;
}

.save-btn {
  background-color: #28a745;
  color: white;
}

.save-btn:hover {
  background-color: #218838;
}

.save-btn:disabled {
  background-color: #8bc3a1;
  cursor: not-allowed;
}

.update-error {
  color: #dc3545;
  font-size: 0.85em;
  margin-top: 5px;
}

.loading-spinner {
  display: inline-block;
  width: 12px;
  height: 12px;
  border: 2px solid rgba(255, 255, 255, 0.3);
  border-top-color: white;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin-right: 5px;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

/* Responsive adjustments */
@media (max-width: 480px) {
  .section-header-content {
    flex-direction: column;
    align-items: flex-start;
  }

  .section-controls {
    width: 100%;
    justify-content: flex-end;
    margin-top: 10px;
  }

  .exclusion-badge {
    margin-right: auto;
  }
}
</style>
