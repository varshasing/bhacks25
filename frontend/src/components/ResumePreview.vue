<template>
  <div class="resume-preview">
    <div class="resume-header">
      <h1 class="name">{{ personalDetails.name || 'Your Name' }}</h1>
      <div class="contact-info">
        <template v-for="(item, index) in contactItems" :key="index">
          <span v-if="index > 0"> | </span>
          <span>{{ item }}</span>
        </template>
      </div>
    </div>

    <!-- Dynamic Sections - Show header for all sections that are in use -->
    <div v-for="section in sections" :key="section.id" class="resume-section">
      <div v-if="section.inUse">
        <!-- Section Header - Always show for sections in use -->
        <h2 class="section-title">{{ section.name.toUpperCase() }}</h2>
        <div class="section-line"></div>

        <!-- Section Content - Only show if has elements -->
        <div v-if="section.elements && section.elements.length > 0">
          <!-- Education Elements -->
          <div v-if="section.sectionType === 'EducationElement'" class="education-items">
            <div v-for="education in section.elements.filter(e => e.inUse)" :key="education.id" class="education-item">
              <div class="item-header">
                <span class="institution">{{ education.school || 'School' }}</span>
                <span class="date">
                  {{ education.startDate ? formatDate(education.startDate) : '' }}
                  {{ education.startDate && (education.endDate || education.currentlyStudying) ? ' -- ' : '' }}
                  {{ education.currentlyStudying ? 'Present' : (education.endDate ? formatDate(education.endDate) : '') }}
                </span>
              </div>
              <div class="item-subheader">
                <span class="degree">{{ education.degree || 'Degree' }}</span>
                <span v-if="education.location" class="location">{{ education.location }}</span>
              </div>
              <div v-if="education.gpa" class="gpa">GPA: {{ education.gpa }}</div>
              <div v-if="education.classes" class="relevant-coursework">
                <strong>Relevant Coursework:</strong> {{ education.classes }}
              </div>
            </div>
          </div>

          <!-- Experience Elements -->
          <div v-else-if="section.sectionType === 'ExperienceElement'" class="experience-items">
            <div v-for="exp in section.elements.filter(item => item.inUse)" :key="exp.id" class="experience-item">
              <div class="item-header">
                <span class="job-title">{{ exp.title }}</span>
                <span class="date">{{ formatDate(exp.startDate) }}{{ exp.startDate && exp.endDate ? ' -- ' : '' }}{{ formatDate(exp.endDate) }}</span>
              </div>
              <div class="item-subheader">
                <span class="organization">{{ exp.organization }}</span>
                <span v-if="exp.location" class="location">{{ exp.location }}</span>
              </div>
              <ul v-if="exp.descriptions && exp.descriptions.length > 0 && exp.descriptions.some(desc => desc.trim())" class="bullet-points">
                <li v-for="(desc, index) in exp.descriptions.filter(d => d.trim())" :key="index">{{ desc }}</li>
              </ul>
            </div>
          </div>

          <!-- List Elements -->
          <div v-else-if="section.sectionType === 'ListElement'" class="list-items">
            <div v-for="listItem in section.elements.filter(item => item.inUse)" :key="listItem.id" class="list-item">
              <div v-if="listItem.categoryName" class="category-header">
                <strong>{{ listItem.categoryName }}:</strong>
              </div>
              <div class="list-content">{{ listItem.items }}</div>
            </div>
          </div>
        </div>

        <!-- Empty section spacing -->
        <div v-else class="empty-section-spacing">
          <!-- This maintains proper spacing for empty sections -->
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, watch } from 'vue';

const props = defineProps({
  personalDetails: {
    type: Object,
    required: true
  },
  educationItems: {
    type: Array,
    required: true
  },
  sections: {
    type: Array,
    required: true
  }
});

// Computed property to build contact items array, filtering out empty values
const contactItems = computed(() => {
  const items = [];
  if (props.personalDetails.phone) items.push(props.personalDetails.phone);
  if (props.personalDetails.email) items.push(props.personalDetails.email);
  if (props.personalDetails.linkedin) items.push(props.personalDetails.linkedin);
  if (props.personalDetails.website) items.push(props.personalDetails.website);
  if (props.personalDetails.location) items.push(props.personalDetails.location);
  return items;
});

// Function to format dates for display
function formatDate(dateStr) {
  if (!dateStr) return '';
  if (dateStr === 'Present') return 'Present';

  try {
    const date = new Date(dateStr);
    if (isNaN(date.getTime())) return dateStr; // Return original if invalid date

    return date.toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'short'
    });
  } catch (error) {
    console.warn('Error formatting date:', dateStr, error);
    return dateStr;
  }
}

// Watch sections for debugging
watch(() => props.sections, (newSections) => {
  console.log('[ResumePreview] Sections updated:', newSections);
  newSections.forEach(section => {
    console.log(`[ResumePreview] Section "${section.name}" (${section.sectionType}) - InUse: ${section.inUse}, Elements: ${section.elements?.length || 0}`);
    if (section.sectionType === 'EducationElement') {
      console.log(`[ResumePreview] Education section "${section.name}" elements:`, section.elements);
    }
  });
}, { deep: true });
</script>

<style scoped>
.resume-preview {
  font-family: 'Computer Modern', 'Latin Modern Roman', 'Times New Roman', serif;
  max-width: 8.5in;
  margin: 0 auto;
  padding: 0.75in;
  background: white;
  color: #000;
  font-size: 11pt;
  line-height: 1.3;
  min-height: 11in;
  box-shadow: 0 0 10px rgba(0,0,0,0.1);
}

.resume-header {
  text-align: center;
  margin-bottom: 0.2in;
}

.name {
  font-size: 20pt;
  font-weight: bold;
  margin: 0;
  margin-bottom: 0.05in;
}

.contact-info {
  font-size: 10pt;
  color: #000;
}

.resume-section {
  margin-bottom: 0.15in;
}

.section-title {
  font-size: 12pt;
  font-weight: bold;
  margin: 0;
  margin-bottom: 0.02in;
  text-transform: uppercase;
  letter-spacing: 0.5pt;
}

.section-line {
  height: 1pt;
  background: #000;
  margin-bottom: 0.1in;
}

.education-item,
.experience-item {
  margin-bottom: 0.1in;
}

.item-header {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  margin-bottom: 0.02in;
}

.institution,
.job-title {
  font-weight: bold;
  font-size: 11pt;
}

.date {
  font-size: 10pt;
  font-style: italic;
}

.item-subheader {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  margin-bottom: 0.05in;
  font-size: 10pt;
}

.degree,
.organization {
  font-style: italic;
}

.location {
  font-style: italic;
}

.gpa,
.relevant-coursework {
  font-size: 10pt;
  margin-bottom: 0.02in;
}

.bullet-points {
  margin: 0;
  padding-left: 0.2in;
  list-style-type: disc;
}

.bullet-points li {
  margin-bottom: 0.02in;
  font-size: 10pt;
}

.list-item {
  margin-bottom: 0.08in;
}

.category-header {
  font-size: 10pt;
  margin-bottom: 0.02in;
}

.list-content {
  font-size: 10pt;
  margin-left: 0.1in;
}

/* Empty section spacing */
.empty-section-spacing {
  height: 0.1in;
  /* Maintains spacing for empty sections */
}

/* Media query for better responsive design */
@media (max-width: 768px) {
  .resume-preview {
    padding: 0.5in;
    font-size: 10pt;
  }

  .name {
    font-size: 18pt;
  }

  .section-title {
    font-size: 11pt;
  }

  .item-header,
  .item-subheader {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.1in;
  }

  .item-header .date,
  .item-subheader .location {
    white-space: nowrap;
  }
}
</style>
