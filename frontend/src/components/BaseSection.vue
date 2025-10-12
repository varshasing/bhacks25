<script setup>
import { ref, computed, onMounted } from 'vue';
import ListElement from './ListElement.vue';
import ExperienceElement from './ExperienceElement.vue';

// 🛑 Key: Define the possible types
const SECTION_TYPES = {
  LIST: 'ListElement',
  EXPERIENCE: 'ExperienceElement'
};

// --- PROPS ---
const props = defineProps({
  name: {
    type: String,
    required: true
  },
  // 🛑 NEW PROP: Defines which element component to use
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
  }

});

// --- STATE & COMPUTED ---
const components = { ListElement, ExperienceElement };
const elementItems = ref([]);

// 🛑 Computed property to determine which element name to display
const elementName = computed(() =>
  props.sectionType === SECTION_TYPES.EXPERIENCE ? 'Experience' : 'Elements'
);


onMounted(() => {
    if (props.elements && props.elements.length > 0) {
        // We use spread operator to copy the array contents
        elementItems.value = [...props.elements];
    }
});

function addElement() {
  const newId = Date.now();

  if (props.sectionType === SECTION_TYPES.EXPERIENCE) {
    // Push an Experience Element with empty initial data.
    // ExperienceElement will see this and set isEditing = true.
    elementItems.value.push({
      sectionType: SECTION_TYPES.EXPERIENCE,
      id: newId,
      organization: '',
      title: '',
      location: '',
      startDate: '',
      endDate: '',
      descriptions: [''],
    });

  } else {
    // Push a List Element with empty initial data.
    // ListElement will see this and set isEditing = true.
    elementItems.value.push({
      sectionType: SECTION_TYPES.LIST,
      id: newId,
      categoryName: '',
      items: '',
      inUse: true
    });
  }
};

function handleDataSubmit(submittedData) {
  // In a real app, you would update your global state here.
  console.log("Final data submitted by element:", submittedData);
}

function handleDeleteItem(idToDelete) {
  const initialLength = elementItems.value.length;
  elementItems.value = elementItems.value.filter(item => item.id !== idToDelete);
  if (elementItems.value.length < initialLength) {
    console.log(`Item with ID ${idToDelete} deleted.`);
  }
}
</script>

<template>
  <div class="component-card">
    <div class="card-header">
      <div class="card-title">{{ props.name }}</div>
      <button class="add-button" @click="addElement">
        <span class="icon">+</span> Add {{ elementName }}
      </button>
    </div>

    <div v-if="elementItems.length === 0" class="no-element-message">
      Click "Add {{ elementName }}" to get started!
    </div>
    <div v-else class="element-list-wrapper">
      <div v-for="item in elementItems" :key="item.id">
        <component :is="components[item.sectionType]" :id="item.id" @dataSubmit="handleDataSubmit"
          @deleteItem="handleDeleteItem" v-bind="item" />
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