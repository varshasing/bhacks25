<template>
  <div class="feedback-view">
    <div class="loading-container" v-if="loading">
      <div class="loading-spinner">
        <div class="spinner-icon">🔄</div>
        <div class="loading-text">
          {{ generatingFeedback ? 'Generating AI feedback...' : 'Loading resume and generating feedback...' }}
        </div>
      </div>
    </div>
    
    <div class="feedback-content" v-else>
      <!-- Left side - Resume Preview -->
      <div class="resume-side">
        <div class="side-header">
          <h2>Resume Preview</h2>
        </div>
        <div class="resume-container">
          <ResumePreview 
            :personalDetails="personalDetails"
            :educationItems="educationItems"
            :sections="sections"
          />
        </div>
      </div>

      <!-- Right side - Feedback -->
      <div class="feedback-side">
        <div class="side-header">
          <h2>AI Feedback</h2>
          <button @click="generateFeedback" class="generate-btn" :disabled="generatingFeedback">
            {{ generatingFeedback ? 'Generating...' : 'Regenerate Feedback' }}
          </button>
        </div>
        
        <div class="feedback-container">
          <!-- Experience Feedback -->
          <div v-if="experienceFeedback.length > 0" class="feedback-section">
            <h3>Experience Feedback</h3>
            <div v-for="exp in experienceFeedback" :key="exp.id" class="feedback-item">
              <div class="feedback-header">
                <h4>{{ exp.title }} at {{ exp.organization }}</h4>
                <div class="feedback-status" :class="{ 'has-feedback': exp.feedback }">
                  {{ exp.feedback ? '✓' : '○' }}
                </div>
              </div>
              <div class="feedback-content" v-if="exp.feedback">
                <p>{{ exp.feedback }}</p>
              </div>
              <div v-else class="no-feedback">
                <em>No feedback available. Click "Generate Feedback" to get AI insights.</em>
              </div>
            </div>
          </div>

          <!-- Project Feedback -->
          <div v-if="projectFeedback.length > 0" class="feedback-section">
            <h3>Project Feedback</h3>
            <div v-for="project in projectFeedback" :key="project.id" class="feedback-item">
              <div class="feedback-header">
                <h4>{{ project.title }}</h4>
                <div class="feedback-status" :class="{ 'has-feedback': project.feedback }">
                  {{ project.feedback ? '✓' : '○' }}
                </div>
              </div>
              <div class="feedback-content" v-if="project.feedback">
                <p>{{ project.feedback }}</p>
              </div>
              <div v-else class="no-feedback">
                <em>No feedback available. Click "Generate Feedback" to get AI insights.</em>
              </div>
            </div>
          </div>

          <!-- No feedback items message -->
          <div v-if="experienceFeedback.length === 0 && projectFeedback.length === 0" class="no-items">
            <div class="no-items-icon">📝</div>
            <h3>No Experience or Projects Found</h3>
            <p>To get feedback, please add some experience or project items to your resume first.</p>
            <router-link to="/builder" class="builder-link">
              Go to Resume Builder
            </router-link>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import ResumePreview from '../components/ResumePreview.vue'

// Reactive data
const loading = ref(true)
const generatingFeedback = ref(false)
const resumeData = ref({
  sections: {},
  personal_details: {}
})

// Computed properties for resume sections
const personalDetails = computed(() => resumeData.value.personal_details || {})

const educationItems = computed(() => {
  const sections = Object.values(resumeData.value.sections || {})
  const educationSection = sections.find(section => 
    section.name.toLowerCase().includes('education')
  )
  return educationSection ? Object.values(educationSection.elements || {}) : []
})

const sections = computed(() => {
  const allSections = Object.values(resumeData.value.sections || {})
  return allSections
    .filter(section => section.name && !section.name.toLowerCase().includes('education'))
    .map(section => ({
      ...section,
      elements: Object.values(section.elements || {}),
      sectionType: section.elements && Object.values(section.elements)[0]?.type + 'Element' || 'ListElement'
    }))
})

// Computed properties for feedback items
const experienceFeedback = computed(() => {
  const allElements = []
  Object.values(resumeData.value.sections || {}).forEach(section => {
    Object.values(section.elements || {}).forEach(element => {
      if (element.type === 'Experience' && element.inUse) {
        allElements.push(element)
      }
    })
  })
  return allElements
})

const projectFeedback = computed(() => {
  const allElements = []
  Object.values(resumeData.value.sections || {}).forEach(section => {
    Object.values(section.elements || {}).forEach(element => {
      if (element.type === 'Project' && element.inUse) {
        allElements.push(element)
      }
    })
  })
  return allElements
})

// Methods
const fetchResume = async () => {
  try {
    const response = await fetch('/api/v1/resume')
    if (response.ok) {
      resumeData.value = await response.json()
    } else {
      console.error('Failed to fetch resume:', response.statusText)
    }
  } catch (error) {
    console.error('Error fetching resume:', error)
  } finally {
    loading.value = false
  }
}

const generateFeedback = async () => {
  if (experienceFeedback.value.length === 0 && projectFeedback.value.length === 0) {
    alert('Please add some experience or project items to your resume first.')
    return
  }
  
  generatingFeedback.value = true
  try {
    const response = await fetch('/api/v1/feedback', {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json'
      }
    })
    
    if (response.ok) {
      resumeData.value = await response.json()
    } else {
      const errorData = await response.json().catch(() => ({}))
      console.error('Failed to generate feedback:', response.statusText, errorData)
      alert(`Failed to generate feedback: ${errorData.detail || response.statusText}`)
    }
  } catch (error) {
    console.error('Error generating feedback:', error)
    alert('Error generating feedback. Please check your connection and try again.')
  } finally {
    generatingFeedback.value = false
  }
}

// Lifecycle
onMounted(async () => {
  await fetchResume()
  // Auto-generate feedback when page loads if there are items to analyze
  if (experienceFeedback.value.length > 0 || projectFeedback.value.length > 0) {
    try {
      await generateFeedback()
    } catch (error) {
      console.error('Failed to auto-generate feedback:', error)
      // Don't show alert on auto-generation failure, user can manually retry
    }
  }
})
</script>

<style scoped>
.feedback-view {
  height: 100vh;
  display: flex;
  flex-direction: column;
}

.loading-container {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100vh;
}

.loading-spinner {
  text-align: center;
  color: #666;
}

.spinner-icon {
  font-size: 2rem;
  margin-bottom: 1rem;
  animation: spin 2s linear infinite;
}

.loading-text {
  font-size: 1.2rem;
}

@keyframes spin {
  from {
    transform: rotate(0deg);
  }
  to {
    transform: rotate(360deg);
  }
}

.feedback-content {
  display: flex;
  height: 100%;
  overflow: hidden;
}

.resume-side, .feedback-side {
  flex: 1;
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.resume-side {
  border-right: 2px solid #e0e0e0;
}

.side-header {
  padding: 1rem;
  background-color: #f8f9fa;
  border-bottom: 1px solid #e0e0e0;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.side-header h2 {
  margin: 0;
  color: #333;
  font-size: 1.5rem;
}

.generate-btn {
  background-color: #007bff;
  color: white;
  border: none;
  padding: 0.5rem 1rem;
  border-radius: 0.375rem;
  cursor: pointer;
  font-size: 0.9rem;
  transition: background-color 0.2s;
}

.generate-btn:hover:not(:disabled) {
  background-color: #0056b3;
}

.generate-btn:disabled {
  background-color: #6c757d;
  cursor: not-allowed;
}

.resume-container, .feedback-container {
  flex: 1;
  overflow-y: auto;
  padding: 1rem;
}

.resume-container {
  background-color: white;
}

.feedback-container {
  background-color: #f8f9fa;
}

.feedback-section {
  margin-bottom: 2rem;
}

.feedback-section h3 {
  color: #333;
  margin-bottom: 1rem;
  font-size: 1.3rem;
  border-bottom: 2px solid #007bff;
  padding-bottom: 0.5rem;
}

.feedback-item {
  background-color: white;
  border-radius: 0.5rem;
  padding: 1rem;
  margin-bottom: 1rem;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  border-left: 4px solid #007bff;
}

.feedback-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 0.5rem;
}

.feedback-header h4 {
  margin: 0;
  color: #333;
  font-size: 1.1rem;
  flex: 1;
}

.feedback-status {
  width: 20px;
  height: 20px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.8rem;
  font-weight: bold;
  background-color: #f8f9fa;
  color: #6c757d;
  border: 2px solid #dee2e6;
}

.feedback-status.has-feedback {
  background-color: #d4edda;
  color: #155724;
  border-color: #28a745;
}

.feedback-content p {
  margin: 0;
  line-height: 1.6;
  color: #555;
}

.no-feedback {
  color: #6c757d;
  font-style: italic;
}

.no-items {
  text-align: center;
  color: #6c757d;
  padding: 3rem 2rem;
}

.no-items-icon {
  font-size: 3rem;
  margin-bottom: 1rem;
}

.no-items h3 {
  color: #333;
  margin-bottom: 1rem;
  font-size: 1.3rem;
}

.no-items p {
  margin-bottom: 1.5rem;
  font-size: 1rem;
  line-height: 1.5;
}

.builder-link {
  display: inline-block;
  background-color: #007bff;
  color: white;
  text-decoration: none;
  padding: 0.75rem 1.5rem;
  border-radius: 0.375rem;
  font-weight: 500;
  transition: background-color 0.2s;
}

.builder-link:hover {
  background-color: #0056b3;
}

/* Responsive design */
@media (max-width: 768px) {
  .feedback-content {
    flex-direction: column;
  }
  
  .resume-side {
    border-right: none;
    border-bottom: 2px solid #e0e0e0;
    max-height: 50vh;
  }
  
  .side-header {
    flex-direction: column;
    gap: 0.5rem;
    align-items: stretch;
  }
  
  .generate-btn {
    width: 100%;
  }
}
</style>