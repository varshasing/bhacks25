<script setup>
import { reactive } from 'vue'
import PersonalInfo from './PersonalInfo.vue'
import EducationInfo from './EducationInfo.vue'
import ResumePreviewPanel from './ResumePreviewPanel.vue'

// Reactive data for live updates
const personalInfo = reactive({
  name: '',
  email: '',
  phone: '',
  portfolio: '',
  linkedin: '',
  github: '',
  location: '',
  link: ''
})

const educationList = reactive([
  { school: '', degree: '', gpa: '', location: '', startDate: '', endDate: '', inUse: false }
])
</script>

<template>
  <div class="resume-builder">
    <div class="form-column">
      <PersonalInfo :personal-info="personalInfo" />
      <EducationInfo :education-list="educationList" />
    </div>

    <div class="preview-column">
      <ResumePreviewPanel
        :personalInfo="personalInfo"
        :educationList="educationList"
      />
    </div>
  </div>
</template>

<style scoped>
.resume-builder {
  display: flex;
  gap: 30px;
  padding: 20px;
}

.form-column {
  flex: 1 1 350px;
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.preview-column {
  flex: 2 1 500px;
  display: flex;
  justify-content: center;
  align-items: flex-start;
}

@media (max-width: 900px) {
  .resume-builder {
    flex-direction: column;
  }
  .preview-column {
    flex: 1 1 100%;
  }
}
</style>
