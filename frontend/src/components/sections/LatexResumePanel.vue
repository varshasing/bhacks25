<script setup>
import { ref, watch, computed } from 'vue'

const props = defineProps({
  personalInfo: Object,
  educationList: Array
})

// Editable LaTeX content
const latexCode = ref('')

// Automatically generate initial LaTeX from form data
const generateLatex = () => {
  const pi = props.personalInfo
  const edu = props.educationList || []
  const eduTex = edu.map(e => 
    `\\resumeSubheading{${e.school}}{${e.location}}{${e.degree}${e.fieldOfStudy ? ', ' + e.fieldOfStudy : ''}}{${e.startYear} -- ${e.endYear}}`
  ).join('\n')

  latexCode.value = `
\\documentclass[letterpaper,11pt]{article}
\\begin{document}
\\begin{center}
\\textbf{\\Huge ${pi.name}} \\\\
${pi.phone} $|$ \\href{mailto:${pi.email}}{${pi.email}} $|$ \\href{${pi.linkedin}}{LinkedIn} $|$ \\href{${pi.github}}{GitHub}
\\end{center}

\\section{Education}
\\resumeSubHeadingListStart
${eduTex}
\\resumeSubHeadingListEnd
\\end{document}
  `
}

// Regenerate when form data changes
watch([() => props.personalInfo, () => props.educationList], generateLatex, { immediate: true })
</script>

<template>
  <div class="latex-panel">
    <h2>Editable LaTeX Code</h2>
    <textarea v-model="latexCode" class="latex-editor"></textarea>
  </div>
</template>

<style scoped>
.latex-panel {
  font-family: 'Gill Sans', sans-serif;
  padding: 15px;
  border: 1px solid #ccc;
  border-radius: 8px;
  background: #fff;
}
.latex-editor {
  width: 100%;
  height: 500px;
  font-family: monospace;
  padding: 10px;
  border-radius: 6px;
  border: 1px solid #bbb;
  background: #f9f9f9;
  white-space: pre-wrap;
  overflow: auto;
}
</style>
