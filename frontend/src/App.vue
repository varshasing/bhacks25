<script setup>
import { ref } from 'vue'
import PersonalInfo from './components/sections/PersonalInfo.vue'
import EducationInfo from './components/sections/EducationInfo.vue'
import LatexResumePanel from './components/sections/LatexResumePanel.vue'

const personalInfo = ref({
  name: '',
  email: '',
  phone: '',
  linkedin: '',
  github: ''
})

const educationList = ref([])
</script>

<template>
  <div class="app-container">
    <div class="left-column">
      <PersonalInfo v-model="personalInfo" />
      <EducationInfo v-model="educationList" />
    </div>
    <div class="right-column">
      <LatexResumePanel :personal-info="personalInfo" :education-list="educationList" />
    </div>
  </div>
</template>

<style scoped>
.app-container {
  display: flex;
  gap: 20px;
  padding: 20px;
}
.left-column, .right-column {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 20px;
}
</style>
