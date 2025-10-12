<script setup>
import { ref, computed, onMounted, useSlots } from 'vue';
import ListElement from './ListElement.vue';
import ExperienceElement from './ExperienceElement.vue';

// Define the possible section types
const SECTION_TYPES = {
  LIST: 'ListElement',
  EXPERIENCE: 'ExperienceElement',
  EDUCATION: 'Education' // Add Education type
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
const emit = defineEmits(['add', 'update:elements']);

// Slots to check if we have a custom element template
const slots = useSlots();

// State
const elementItems = ref([]);
const components = { ListElement, ExperienceElement };

// Computed to determine which element name to display
const elementName = computed(() => {
  if (props.sectionType === SECTION_TYPES.EXPERIENCE) return 'Experience';
  if (props.sectionType === SECTION_TYPES.EDUCATION) return 'Education';
  return 'Element';
});

// Using the element slot
const hasElementSlot = computed(() => !!slots.element);

onMounted(() => {
  if (props.elements && props.elements.length > 0) {
    // Copy the array contents
    elementItems.value = [...props.elements];
  }
});

function addElement() {
  // If we have a custom add handler (for Education), use that
  if (props.allowAdd) {
    emit('add');
    return;
  }

  // Otherwise handle default elements
  const newId = Date.now();

  // Check which type to add based on section type
  if (props.sectionType === SECTION_TYPES.EXPERIENCE || props.sectionType === 'ExperienceElement') {
    // Add an Experience Element
    const newElement = {
      sectionType: SECTION_TYPES.EXPERIENCE,
      id: newId,
      organization: '',
      title: '',
      location: '',
      startDate: '',
      endDate: '',
      descriptions: [''],
      isEditing: true,
      inUse: true
    };

    elementItems.value.push(newElement);
    emit('update:elements', elementItems.value);

  } else {
    // Add a List Element
    const newElement = {
      sectionType: SECTION_TYPES.LIST,
      id: newId,
      categoryName: '',
      items: '',
      isEditing: true,
      inUse: true
    };

    elementItems.value.push(newElement);
    emit('update:elements', elementItems.value);
  }
}

function handleDataSubmit(submittedData) {
  console.log("Final data submitted by element:", submittedData);
  // Update the elements array
  emit('update:elements', elementItems.value);
}

function handleDeleteItem(idToDelete) {
  const initialLength = elementItems.value.length;
  elementItems.value = elementItems.value.filter(item => item.id !== idToDelete);

  if (elementItems.value.length < initialLength) {
    console.log(`Item with ID ${idToDelete} deleted.`);
    emit('update:elements', elementItems.value);
  }
}
</script>

<template>
  <div class="component-card">
    <div class="card-header">
      <div class="card-title">{{ props.name }}</div>
      <button class="add-button" @click="addElement">
        <span class="icon">+</span> {{ addButtonText || `Add ${elementName}` }}
      </button>
    </div>

    <div v-if="(elementItems.length === 0 && !hasElementSlot) || (props.elements.length === 0 && hasElementSlot)" class="no-element-message">
      Click "{{ addButtonText || `Add ${elementName}` }}" to get started!
    </div>

    <!-- Use the slot for custom elements when provided (like Education) -->
    <div v-if="hasElementSlot" class="element-list-wrapper">
      <div v-for="(element, index) in props.elements" :key="element.id">
        <slot name="element" :element="element" :index="index"></slot>
      </div>
    </div>

    <!-- Use the built-in components for standard elements -->
    <div v-else class="element-list-wrapper">
      <div v-for="item in elementItems" :key="item.id">
        <component
          :is="components[item.sectionType]"
          :id="item.id"
          @dataSubmit="handleDataSubmit"
          @deleteItem="handleDeleteItem"
          v-bind="item"
        />
      </div>
    </div>

  </div>
</template>

<style scoped>
/* Base container */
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
  margin-left: 15px;
  font-weight: 600;
}

.card-title {
  color: #333;
  font-size: 1.3em;
}

.add-button {
  background-color: #ffffff;
  color: #555;
  border: 1.5px solid #ddd;
  border-radius: 5px;
  padding: 8px 15px;
  margin-right: 15px;
  font-size: 0.95em;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 5px;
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

.no-element-message {
  text-align: center;
  padding: 20px;
  color: #6c757d;
  border: 1px dashed #e0e0e0;
  border-radius: 4px;
  margin-top: 10px;
}
</style>
