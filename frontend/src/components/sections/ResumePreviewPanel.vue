<script setup>
import { defineProps } from 'vue'
const props = defineProps({
  personalInfo: Object,
  educationList: Array
})
</script>

<template>
  <div class="resume-preview-panel">
    <header class="header">
      <h1>{{ props.personalInfo.name || 'Your Name' }}</h1>
      <p>
        {{ props.personalInfo.location || 'Location' }} |
        {{ props.personalInfo.phone || 'Phone' }} |
        {{ props.personalInfo.email || 'Email' }}
      </p>
      <div class="links">
        <a v-if="props.personalInfo.portfolio" :href="props.personalInfo.portfolio" target="_blank">Portfolio</a>
        <a v-if="props.personalInfo.linkedin" :href="props.personalInfo.linkedin" target="_blank">LinkedIn</a>
        <a v-if="props.personalInfo.github" :href="props.personalInfo.github" target="_blank">GitHub</a>
        <a v-if="props.personalInfo.link" :href="props.personalInfo.link" target="_blank">Additional</a>
      </div>
    </header>

    <section v-if="props.educationList.length">
      <h2>Education</h2>
      <div v-for="(edu, index) in props.educationList" :key="index" class="education-entry">
        <h3>{{ edu.degree || 'Degree' }} – {{ edu.school || 'School' }}</h3>
        <p>{{ edu.location || 'Location' }}</p>
        <p>{{ edu.startDate || 'Start' }} – {{ edu.inUse ? 'Present' : edu.endDate || 'End' }}<span v-if="edu.gpa"> | GPA: {{ edu.gpa }}</span></p>
      </div>
    </section>
  </div>
</template>

<style scoped>
.resume-preview-panel {
  width: 800px;
  padding: 20px;
  background: #fff;
  border-radius: 8px;
  font-family: 'Gill Sans', sans-serif;
  box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}

.header h1 {
  font-size: 2em;
  margin-bottom: 5px;
}

.header p {
  margin: 0;
  font-size: 0.9em;
  color: #666;
}

.links a {
  margin-right: 10px;
  color: #4f46e5;
  text-decoration: none;
  font-weight: 500;
}

.links a:hover {
  text-decoration: underline;
}

section {
  margin-top: 25px;
}

section h2 {
  font-size: 1.3em;
  border-bottom: 2px solid #eee;
  padding-bottom: 5px;
  margin-bottom: 10px;
}

.education-entry h3 {
  margin: 0;
  font-weight: 600;
}

.education-entry p {
  margin: 2px 0;
  font-size: 0.9em;
  color: #555;
}
</style>
