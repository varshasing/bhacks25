<script setup>
import { ref } from 'vue';

// Reactive array to hold our 'element' items.
// When we add items to this, our component will dynamically grow.
const elementItems = ref([]);

// Function to simulate adding a new element item.
// For now, it just pushes a simple placeholder object.
// In a real app, this would likely open a form.
function addElement() {
  elementItems.value.push({
    id: elementItems.value.length + 1, // Simple unique ID
    // You might add more properties here for actual element data
  });
  console.log('Added a new element item. Total:', elementItems.value.length);
}
</script>

<template>
  <div class="element-card">
    <div class="card-header">
      <h2 class="card-title">Work Element</h2>
      <button class="add-button" @click="addElement">
        <span class="icon">+</span> Add Element
      </button>
    </div>

    <div class="element-list">
      <div v-if="elementItems.length === 0" class="no-element-message">
        Click "Add Element" to get started!
      </div>
      <div v-else>
        <p v-for="item in elementItems" :key="item.id" class="temp-element-item">
          [Element Item #{{ item.id }} - Placeholder]
        </p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.element-card {
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  padding: 20px;
  margin: 40px;
  margin-bottom: 20px;
  background-color: #fff;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px; /* Space between header and content */
}

.card-title {
  font-size: 1.5em; /* Adjust as needed */
  font-weight: 600;
  color: #333;
  margin: 0;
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
  gap: 5px; /* Space between icon and text */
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

.element-list {
  /* This container will naturally grow as child components are added */
  display: flex;
  flex-direction: column;
  gap: 15px; /* Space between individual element items */
}

.no-element-message {
  color: #888;
  font-style: italic;
  text-align: center;
  padding: 20px;
  background-color: #ffffff;
  border-radius: 5px;
}

.temp-element-item {
  border: 1px dashed #bbb;
  padding: 10px;
  border-radius: 5px;
  background-color: #fefefe;
  color: #666;
}
</style>