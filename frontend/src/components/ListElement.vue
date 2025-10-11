<template>
  <div class="element-card">

    <div class="category-title">{{ props.categoryName }}</div>

    <div class="skill-input-container">

      <span v-if="props.items && props.items.length > 0" class="skill-string">
        {{ props.items }}
      </span>

      <span v-else class="no-items-message">
        No items defined for this category.
      </span>

    </div>
  </div>
</template>

<script setup>
// Define props, matching the structure you send from the parent
const props = defineProps({
  // Assuming parent now passes a STRING for the name, based on recent code structure
  categoryName: {
    type: String,
    required: true
  },
  items: {
    type: String,
    required: true
  },
  id: {
    type: Number,
    required: true
  },
});
</script>

<style scoped>

.element-card {
  /* Simple wrapper for vertical stacking */
  margin-right: 30px;
  margin-bottom: 15px; /* Increased bottom margin for better separation */
  background-color: transparent;
  box-shadow: none;
  border: none;
}

.category-title {
  /* Clean, professional title style */
  margin-bottom: 8px;
  font-size: 1.05em;
  margin-top: 0;
  font-weight: 0;

}

/*
|----------------------------------------------------------
| INPUT CONTAINER STYLES (UI Focus)
|----------------------------------------------------------
*/
.skill-input-container {
  /* Core look matching the resume style */
  border: 1px solid #ced4da; /* Slightly darker, cleaner border */
  border-radius: 6px; /* Smooth corners */
  padding: 10px 15px; /* Increased horizontal padding */
  min-height: 20px;
  width: 100%;
  background-color: #ffffff;
  display: flex;
  align-items: center; /* Center content vertically */
  transition: border-color 0.2s ease, box-shadow 0.2s ease;
}



.skill-string {
  color: #495057; /* Professional text color */
  font-size: 0.95em;
  line-height: 1.4; /* Better readability */
}

.no-items-message {
  color: #adb5bd; /* Lighter gray for placeholder */
  font-style: italic;
  font-size: 0.95em;
}
</style>