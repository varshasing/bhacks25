<template>
  <div class="latex-editor-container">
    <div class="editor-header">
      <h1>LaTeX Editor & PDF Preview</h1>
      <div class="header-actions">
        <button @click="generateFromResume" class="btn btn-secondary">
          Load Resume
        </button>
        <button @click="compilePDF" :disabled="isCompiling" class="btn btn-primary">
          {{ isCompiling ? 'Compiling...' : 'Compile PDF' }}
        </button>
      </div>
    </div>

    <div class="editor-content">
      <div class="left-panel">
        <div class="panel-header">
          <h3>LaTeX Editor</h3>
          <div class="editor-controls">
            <button @click="copyLatexCode" class="btn btn-info btn-copy" title="Copy LaTeX Code">
              📋 
            </button>
            <button @click="resetToTemplate" class="btn btn-small">Reset to Template</button>
          </div>
        </div>
        <textarea
          v-model="latexCode"
          class="latex-editor"
          placeholder="Enter your LaTeX code here..."
          spellcheck="false"
        ></textarea>
      </div>

      <div class="right-panel">
        <div class="panel-header">
          <h3>PDF Preview</h3>
          <div class="preview-controls">
            <span v-if="lastCompiled" class="last-compiled">
              Last compiled: {{ formatTime(lastCompiled) }}
            </span>
          </div>
        </div>
        <div class="pdf-preview-container">
          <div v-if="isCompiling" class="loading-state">
            <div class="spinner"></div>
            <p>Compiling PDF...</p>
          </div>
          <div v-else-if="compilationError" class="error-state">
            <h4>Compilation Error</h4>
            <pre>{{ compilationError }}</pre>
            <button @click="compilePDF" class="btn btn-primary">Try Again</button>
          </div>
          <iframe
            v-else-if="pdfUrl"
            :src="pdfUrl"
            class="pdf-frame"
            title="PDF Preview"
          ></iframe>
          <div v-else class="empty-state">
            <p>Click "Compile PDF" to see the preview</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue';

// Reactive state
const latexCode = ref('');
const pdfUrl = ref('');
const pdfBlob = ref(null);
const isCompiling = ref(false);
const compilationError = ref('');
const lastCompiled = ref(null);

// Jake's Resume LaTeX Template
const jakeResumeTemplate = `%-------------------------
% Resume in Latex
% Author : Jake Gutierrez
% Based off of: https://github.com/sb2nov/resume
% License : MIT
%------------------------

\\documentclass[letterpaper,11pt]{article}

\\usepackage{latexsym}
\\usepackage[empty]{fullpage}
\\usepackage{titlesec}
\\usepackage{marvosym}
\\usepackage[usenames,dvipsnames]{color}
\\usepackage{verbatim}
\\usepackage{enumitem}
\\usepackage[hidelinks]{hyperref}
\\usepackage{fancyhdr}
\\usepackage[english]{babel}
\\usepackage{tabularx}
\\input{glyphtounicode}


%----------FONT OPTIONS----------
% sans-serif
% \\usepackage[sfdefault]{FiraSans}
% \\usepackage[sfdefault]{roboto}
% \\usepackage[sfdefault]{noto-sans}
% \\usepackage[default]{sourcesanspro}

% serif
% \\usepackage{CormorantGaramond}
% \\usepackage{charter}


\\pagestyle{fancy}
\\fancyhf{} % clear all header and footer fields
\\fancyfoot{}
\\renewcommand{\\headrulewidth}{0pt}
\\renewcommand{\\footrulewidth}{0pt}

% Adjust margins
\\addtolength{\\oddsidemargin}{-0.5in}
\\addtolength{\\evensidemargin}{-0.5in}
\\addtolength{\\textwidth}{1in}
\\addtolength{\\topmargin}{-.5in}
\\addtolength{\\textheight}{1.0in}

\\urlstyle{same}

\\raggedbottom
\\raggedright
\\setlength{\\tabcolsep}{0in}

% Sections formatting
\\titleformat{\\section}{
  \\vspace{-4pt}\\scshape\\raggedright\\large
}{}{0em}{}[\\color{black}\\titlerule \\vspace{-5pt}]

% Ensure that generate pdf is machine readable/ATS parsable
\\pdfgentounicode=1

%-------------------------
% Custom commands
\\newcommand{\\resumeItem}[1]{
  \\item\\small{
    {#1 \\vspace{-2pt}}
  }
}

\\newcommand{\\resumeSubheading}[4]{
  \\vspace{-2pt}\\item
    \\begin{tabular*}{0.97\\textwidth}[t]{l@{\\extracolsep{\\fill}}r}
      \\textbf{#1} & #2 \\\\
      \\textit{\\small#3} & \\textit{\\small #4} \\\\
    \\end{tabular*}\\vspace{-7pt}
}

\\newcommand{\\resumeSubSubheading}[2]{
    \\item
    \\begin{tabular*}{0.97\\textwidth}{l@{\\extracolsep{\\fill}}r}
      \\textit{\\small#1} & \\textit{\\small #2} \\\\
    \\end{tabular*}\\vspace{-7pt}
}

\\newcommand{\\resumeProjectHeading}[2]{
    \\item
    \\begin{tabular*}{0.97\\textwidth}{l@{\\extracolsep{\\fill}}r}
      \\small#1 & #2 \\\\
    \\end{tabular*}\\vspace{-7pt}
}

\\newcommand{\\resumeSubItem}[1]{\\resumeItem{#1}\\vspace{-4pt}}

\\renewcommand\\labelitemii{$\\vcenter{\\hbox{\\tiny$\\bullet$}}$}

\\newcommand{\\resumeSubHeadingListStart}{\\begin{itemize}[leftmargin=0.15in, label={}]}
\\newcommand{\\resumeSubHeadingListEnd}{\\end{itemize}}
\\newcommand{\\resumeItemListStart}{\\begin{itemize}}
\\newcommand{\\resumeItemListEnd}{\\end{itemize}\\vspace{-5pt}}

%-------------------------------------------
%%%%%%  RESUME STARTS HERE  %%%%%%%%%%%%%%%%%%%%%%%%%%%%


\\begin{document}

%----------HEADING----------
% \\begin{tabular*}{\\textwidth}{l@{\\extracolsep{\\fill}}r}
%   \\textbf{\\href{http://sourabhbajaj.com/}{\\Large Sourabh Bajaj}} & Email : \\href{mailto:sourabh@sourabhbajaj.com}{sourabh@sourabhbajaj.com}\\\\
%   \\href{http://sourabhbajaj.com/}{http://www.sourabhbajaj.com} & Mobile : +1-123-456-7890 \\\\
% \\end{tabular*}

\\begin{center}
    \\textbf{\\Huge \\scshape Jake Ryan} \\\\ \\vspace{1pt}
    \\small 123-456-7890 $|$ \\href{mailto:x@x.com}{\\underline{jake@su.edu}} $|$ 
    \\href{https://linkedin.com/in/...}{\\underline{linkedin.com/in/jake}} $|$
    \\href{https://github.com/...}{\\underline{github.com/jake}}
\\end{center}


%-----------EDUCATION-----------
\\section{Education}
  \\resumeSubHeadingListStart
    \\resumeSubheading
      {Southwestern University}{Georgetown, TX}
      {Bachelor of Arts in Computer Science, Minor in Business}{Aug. 2018 -- May 2021}
    \\resumeSubheading
      {Blinn College}{Bryan, TX}
      {Associate's in Liberal Arts}{Aug. 2014 -- May 2018}
  \\resumeSubHeadingListEnd


%-----------EXPERIENCE-----------
\\section{Experience}
  \\resumeSubHeadingListStart

    \\resumeSubheading
      {Undergraduate Research Assistant}{June 2020 -- Present}
      {Texas A\\&M University}{College Station, TX}
      \\resumeItemListStart
        \\resumeItem{Developed a REST API using FastAPI and PostgreSQL to store data from learning management systems}
        \\resumeItem{Developed a full-stack web application using Flask, React, PostgreSQL and Docker to analyze GitHub data}
        \\resumeItem{Explored ways to visualize GitHub collaboration in a classroom setting}
      \\resumeItemListEnd
      
% -----------Multiple Positions Heading-----------
%    \\resumeSubSubheading
%     {Software Engineer I}{Oct 2014 - Sep 2016}
%     \\resumeItemListStart
%        \\resumeItem{Apache Beam}
%          {Apache Beam is a unified model for defining both batch and streaming data-parallel processing pipelines}
%     \\resumeItemListEnd
%    \\resumeSubHeadingListEnd
%-------------------------------------------

    \\resumeSubheading
      {Information Technology Support Specialist}{Sep. 2018 -- Present}
      {Southwestern University}{Georgetown, TX}
      \\resumeItemListStart
        \\resumeItem{Communicate with managers to set up campus computers used on campus}
        \\resumeItem{Assess and troubleshoot computer problems brought by students, faculty and staff}
        \\resumeItem{Maintain upkeep of computers, classroom equipment, and 200 printers across campus}
    \\resumeItemListEnd

    \\resumeSubheading
      {Artificial Intelligence Research Assistant}{May 2019 -- July 2019}
      {Southwestern University}{Georgetown, TX}
      \\resumeItemListStart
        \\resumeItem{Explored methods to generate video game dungeons based off of \\emph{The Legend of Zelda}}
        \\resumeItem{Developed a game in Java to test the generated dungeons}
        \\resumeItem{Contributed 50K+ lines of code to an established codebase via Git}
        \\resumeItem{Conducted  a human subject study to determine which video game dungeon generation technique is enjoyable}
        \\resumeItem{Wrote an 8-page paper and gave multiple presentations on-campus}
        \\resumeItem{Presented virtually to the World Conference on Computational Intelligence}
      \\resumeItemListEnd

  \\resumeSubHeadingListEnd


%-----------PROJECTS-----------
\\section{Projects}
    \\resumeSubHeadingListStart
      \\resumeProjectHeading
          {\\textbf{Gitlytics} $|$ \\emph{Python, Flask, React, PostgreSQL, Docker}}{June 2020 -- Present}
          \\resumeItemListStart
            \\resumeItem{Developed a full-stack web application using with Flask serving a REST API with React as the frontend}
            \\resumeItem{Implemented GitHub OAuth to get data from user's repositories}
            \\resumeItem{Visualized GitHub data to show collaboration}
            \\resumeItem{Used Celery and Redis for asynchronous tasks}
          \\resumeItemListEnd
      \\resumeProjectHeading
          {\\textbf{Simple Paintball} $|$ \\emph{Spigot API, Java, Maven, TravisCI, Git}}{May 2018 -- May 2020}
          \\resumeItemListStart
            \\resumeItem{Developed a Minecraft server plugin to entertain kids during free time for a previous job}
            \\resumeItem{Published plugin to websites gaining 2K+ downloads and an average 4.5/5-star review}
            \\resumeItem{Implemented continuous delivery using TravisCI to build the plugin upon new a release}
            \\resumeItem{Collaborated with Minecraft server administrators to suggest features and get feedback about the plugin}
          \\resumeItemListEnd
    \\resumeSubHeadingListEnd



%
%-----------PROGRAMMING SKILLS-----------
\\section{Technical Skills}
 \\begin{itemize}[leftmargin=0.15in, label={}]
    \\small{\\item{
     \\textbf{Languages}{: Java, Python, C/C++, SQL (Postgres), JavaScript, HTML/CSS, R} \\\\
     \\textbf{Frameworks}{: React, Node.js, Flask, JUnit, WordPress, Material-UI, FastAPI} \\\\
     \\textbf{Developer Tools}{: Git, Docker, TravisCI, Google Cloud Platform, VS Code, Visual Studio, PyCharm, IntelliJ, Eclipse} \\\\
     \\textbf{Libraries}{: pandas, NumPy, Matplotlib}
    }}
 \\end{itemize}


%-------------------------------------------
\\end{document}`;

// Initialize with template
onMounted(() => {
  latexCode.value = jakeResumeTemplate;
});

// Cleanup object URLs
onUnmounted(() => {
  if (pdfUrl.value) {
    URL.revokeObjectURL(pdfUrl.value);
  }
});

// Generate LaTeX from current resume data
async function generateFromResume() {
  try {
    // Fetch current resume data from the API
    const response = await fetch('/api/v1/resume');
    if (!response.ok) {
      throw new Error('Failed to fetch resume data');
    }
    
    const resumeData = await response.json();
    
    // Convert resume data to LaTeX
    latexCode.value = convertResumeToLaTeX(resumeData);
    
  } catch (error) {
    console.error('Error generating from resume:', error);
    // Fallback to template
    latexCode.value = jakeResumeTemplate;
  }
}

// Convert resume data to Jake's LaTeX template format
function convertResumeToLaTeX(resumeData) {
  const { personal_details, sections } = resumeData;
  
  // Build the header
  const name = personal_details?.name || 'Your Name';
  const phone = personal_details?.phone || '123-456-7890';
  const email = personal_details?.email || 'email@email.com';
  const linkedin = personal_details?.linkedin || 'linkedin.com/in/username';
  const website = personal_details?.website || 'github.com/username';
  
  let latex = `%-------------------------
% Resume in Latex
% Author : Jake Gutierrez
% Based off of: https://github.com/sb2nov/resume
% License : MIT
%------------------------

\\documentclass[letterpaper,11pt]{article}

\\usepackage{latexsym}
\\usepackage[empty]{fullpage}
\\usepackage{titlesec}
\\usepackage{marvosym}
\\usepackage[usenames,dvipsnames]{color}
\\usepackage{verbatim}
\\usepackage{enumitem}
\\usepackage[hidelinks]{hyperref}
\\usepackage{fancyhdr}
\\usepackage[english]{babel}
\\usepackage{tabularx}
\\input{glyphtounicode}

\\pagestyle{fancy}
\\fancyhf{}
\\fancyfoot{}
\\renewcommand{\\headrulewidth}{0pt}
\\renewcommand{\\footrulewidth}{0pt}

\\addtolength{\\oddsidemargin}{-0.5in}
\\addtolength{\\evensidemargin}{-0.5in}
\\addtolength{\\textwidth}{1in}
\\addtolength{\\topmargin}{-.5in}
\\addtolength{\\textheight}{1.0in}

\\urlstyle{same}
\\raggedbottom
\\raggedright
\\setlength{\\tabcolsep}{0in}

\\titleformat{\\section}{
  \\vspace{-4pt}\\scshape\\raggedright\\large
}{}{0em}{}[\\color{black}\\titlerule \\vspace{-5pt}]

\\pdfgentounicode=1

\\newcommand{\\resumeItem}[1]{
  \\item\\small{
    {#1 \\vspace{-2pt}}
  }
}

\\newcommand{\\resumeSubheading}[4]{
  \\vspace{-2pt}\\item
    \\begin{tabular*}{0.97\\textwidth}[t]{l@{\\extracolsep{\\fill}}r}
      \\textbf{#1} & #2 \\\\
      \\textit{\\small#3} & \\textit{\\small #4} \\\\
    \\end{tabular*}\\vspace{-7pt}
}

\\newcommand{\\resumeSubSubheading}[2]{
    \\item
    \\begin{tabular*}{0.97\\textwidth}{l@{\\extracolsep{\\fill}}r}
      \\textit{\\small#1} & \\textit{\\small #2} \\\\
    \\end{tabular*}\\vspace{-7pt}
}

\\newcommand{\\resumeProjectHeading}[2]{
    \\item
    \\begin{tabular*}{0.97\\textwidth}{l@{\\extracolsep{\\fill}}r}
      \\small#1 & #2 \\\\
    \\end{tabular*}\\vspace{-7pt}
}

\\newcommand{\\resumeSubItem}[1]{\\resumeItem{#1}\\vspace{-4pt}}

\\renewcommand\\labelitemii{$\\vcenter{\\hbox{\\tiny$\\bullet$}}$}

\\newcommand{\\resumeSubHeadingListStart}{\\begin{itemize}[leftmargin=0.15in, label={}]}
\\newcommand{\\resumeSubHeadingListEnd}{\\end{itemize}}
\\newcommand{\\resumeItemListStart}{\\begin{itemize}}
\\newcommand{\\resumeItemListEnd}{\\end{itemize}\\vspace{-5pt}}

\\begin{document}

%----------HEADING----------
\\begin{center}
    \\textbf{\\Huge \\scshape ${escapeLatex(name)}} \\\\ \\vspace{1pt}
    \\small ${escapeLatex(phone)} $|$ \\href{mailto:${escapeLatex(email)}}{\\underline{${escapeLatex(email)}}} $|$ 
    \\href{${escapeLatex(linkedin)}}{\\underline{${escapeLatex(linkedin)}}} $|$
    \\href{${escapeLatex(website)}}{\\underline{${escapeLatex(website)}}}
\\end{center}

`;

  // Add sections
  if (sections) {
    Object.values(sections).forEach(section => {
      if (!section.inUse) return;
      
      latex += `%-----------${section.name.toUpperCase()}-----------\n`;
      latex += `\\section{${escapeLatex(section.name)}}\n`;
      
      if (section.name.toLowerCase() === 'education') {
        latex += generateEducationSection(section.elements);
      } else if (section.elements && Object.keys(section.elements).length > 0) {
        const firstElement = Object.values(section.elements)[0];
        if (firstElement.type === 'Experience') {
          latex += generateExperienceSection(section.elements);
        } else if (firstElement.type === 'List') {
          latex += generateSkillsSection(section.elements);
        }
      }
      
      latex += '\n';
    });
  }
  
  latex += '\\end{document}';
  return latex;
}

function generateEducationSection(elements) {
  let latex = '  \\resumeSubHeadingListStart\n';
  
  Object.values(elements).forEach(edu => {
    if (!edu.inUse) return;
    
    const school = escapeLatex(edu.school || '');
    const location = escapeLatex(edu.location || '');
    const degree = escapeLatex(edu.degree || '');
    const startDate = escapeLatex(edu.start_date || edu.startDate || '');
    const endDate = escapeLatex(edu.end_date || edu.endDate || '');
    
    latex += `    \\resumeSubheading\n`;
    latex += `      {${school}}{${location}}\n`;
    latex += `      {${degree}}{${startDate} -- ${endDate}}\n`;
  });
  
  latex += '  \\resumeSubHeadingListEnd\n';
  return latex;
}

function generateExperienceSection(elements) {
  let latex = '  \\resumeSubHeadingListStart\n';
  
  Object.values(elements).forEach(exp => {
    if (!exp.inUse) return;
    
    const title = escapeLatex(exp.title || '');
    const startDate = escapeLatex(exp.startDate || '');
    const endDate = escapeLatex(exp.endDate || '');
    const organization = escapeLatex(exp.organization || '');
    const location = escapeLatex(exp.location || '');
    
    latex += `    \\resumeSubheading\n`;
    latex += `      {${title}}{${startDate} -- ${endDate}}\n`;
    latex += `      {${organization}}{${location}}\n`;
    
    if (exp.descriptions && exp.descriptions.length > 0) {
      latex += `      \\resumeItemListStart\n`;
      exp.descriptions.forEach(desc => {
        if (desc.trim()) {
          latex += `        \\resumeItem{${escapeLatex(desc)}}\n`;
        }
      });
      latex += `      \\resumeItemListEnd\n`;
    }
  });
  
  latex += '  \\resumeSubHeadingListEnd\n';
  return latex;
}

function generateSkillsSection(elements) {
  let latex = ' \\begin{itemize}[leftmargin=0.15in, label={}]\n    \\small{\\item{\n';
  
  Object.values(elements).forEach(item => {
    if (!item.inUse) return;
    
    const categoryName = escapeLatex(item.categoryName || '');
    const items = escapeLatex(item.items || '');
    
    if (categoryName && items) {
      latex += `     \\textbf{${categoryName}}{: ${items}} \\\\\n`;
    }
  });
  
  latex += '    }}\n \\end{itemize}\n';
  return latex;
}

function escapeLatex(text) {
  if (!text) return '';
  return text.toString()
    .replace(/\\/g, '\\textbackslash{}')
    .replace(/[{}]/g, '\\$&')
    .replace(/[$%&_#^~]/g, '\\$&');
}

// Compile PDF
async function compilePDF() {
  if (!latexCode.value.trim()) {
    alert('Please enter LaTeX code first');
    return;
  }

  isCompiling.value = true;
  compilationError.value = '';

  try {
    const response = await fetch('/api/v1/generate-pdf', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        latex_code: latexCode.value
      }),
    });

    if (!response.ok) {
      const errorText = await response.text();
      throw new Error(`Compilation failed: ${errorText}`);
    }

    const blob = await response.blob();
    pdfBlob.value = blob;

    // Revoke previous URL
    if (pdfUrl.value) {
      URL.revokeObjectURL(pdfUrl.value);
    }

    // Create new URL
    pdfUrl.value = URL.createObjectURL(blob);
    lastCompiled.value = new Date();

  } catch (error) {
    console.error('PDF compilation error:', error);
    compilationError.value = 'Compilation failed. Please check your LaTeX code and make sure that all your inputs are complete.';
  } finally {
    isCompiling.value = false;
  }
}



// Reset to template
function resetToTemplate() {
  if (confirm('Are you sure you want to reset to the template? This will lose your current changes.')) {
    latexCode.value = jakeResumeTemplate;
  }
}

// Copy LaTeX code to clipboard
async function copyLatexCode(event) {
  if (!latexCode.value.trim()) {
    alert('No LaTeX code to copy');
    return;
  }

  try {
    await navigator.clipboard.writeText(latexCode.value);
    
    // Show a temporary success message
    const button = event.target;
    const originalText = button.textContent;
    button.textContent = '✅ Copied!';
    button.style.backgroundColor = '#28a745';
    
    setTimeout(() => {
      button.textContent = originalText;
      button.style.backgroundColor = '';
    }, 2000);
    
  } catch (error) {
    console.error('Failed to copy LaTeX code:', error);
    
    // Fallback for older browsers
    try {
      const textArea = document.createElement('textarea');
      textArea.value = latexCode.value;
      textArea.style.position = 'fixed';
      textArea.style.left = '-9999px';
      document.body.appendChild(textArea);
      textArea.select();
      document.execCommand('copy');
      document.body.removeChild(textArea);
      
      alert('LaTeX code copied to clipboard!');
    } catch (fallbackError) {
      console.error('Fallback copy failed:', fallbackError);
      alert('Failed to copy LaTeX code. Please select and copy manually.');
    }
  }
}

// Format time
function formatTime(date) {
  return date.toLocaleTimeString();
}
</script>

<style scoped>
.latex-editor-container {
  height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: #f5f5f5;
}

.editor-header {
  background: white;
  padding: 20px;
  border-bottom: 1px solid #e0e0e0;
  display: flex;
  justify-content: space-between;
  align-items: center;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

.editor-header h1 {
  margin: 0;
  color: #333;
  font-size: 1.5em;
}

.header-actions {
  display: flex;
  gap: 10px;
}

.editor-content {
  flex: 1;
  display: flex;
  min-height: 0;
}

.left-panel,
.right-panel {
  flex: 1;
  display: flex;
  flex-direction: column;
  background: white;
  margin: 10px;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.panel-header {
  padding: 15px 20px;
  border-bottom: 1px solid #e0e0e0;
  display: flex;
  justify-content: space-between;
  align-items: center;
  background-color: #f8f9fa;
  border-radius: 8px 8px 0 0;
}

.panel-header h3 {
  margin: 0;
  color: #333;
  font-size: 1.1em;
}

.editor-controls,
.preview-controls {
  display: flex;
  align-items: center;
  gap: 10px;
}

.last-compiled {
  font-size: 0.9em;
  color: #666;
}

.latex-editor {
  flex: 1;
  border: none;
  outline: none;
  font-family: 'Monaco', 'Menlo', 'Ubuntu Mono', monospace;
  font-size: 14px;
  line-height: 1.5;
  padding: 20px;
  resize: none;
  background-color: #fafafa;
}

.pdf-preview-container {
  flex: 1;
  position: relative;
  display: flex;
  flex-direction: column;
}

.pdf-frame {
  flex: 1;
  border: none;
  background: white;
}

.loading-state,
.error-state,
.empty-state {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  color: #666;
  background-color: #f9f9f9;
}

.spinner {
  width: 40px;
  height: 40px;
  border: 4px solid #f3f3f3;
  border-top: 4px solid #007bff;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin-bottom: 10px;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.error-state pre {
  background: #f8f8f8;
  padding: 15px;
  border-radius: 4px;
  margin: 10px 0;
  font-size: 12px;
  max-width: 80%;
  overflow-x: auto;
}

.error-state h4 {
  color: #dc3545;
  margin-bottom: 10px;
}

/* Button Styles */
.btn {
  padding: 8px 16px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.2s;
  text-decoration: none;
  display: inline-flex;
  align-items: center;
  justify-content: center;
}

.btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.btn-primary {
  background-color: #007bff;
  color: white;
}

.btn-primary:hover:not(:disabled) {
  background-color: #0056b3;
}

.btn-secondary {
  background-color: #6c757d;
  color: white;
}

.btn-secondary:hover:not(:disabled) {
  background-color: #545b62;
}

.btn-success {
  background-color: #28a745;
  color: white;
}

.btn-success:hover:not(:disabled) {
  background-color: #1e7e34;
}

.btn-info {
  background-color: #17a2b8;
  color: white;
}

.btn-info:hover:not(:disabled) {
  background-color: #117a8b;
}

.btn-small {
  padding: 6px 12px;
  font-size: 12px;
  background-color: #f8f9fa;
  color: #495057;
  border: 1px solid #dee2e6;
}

.btn-small:hover {
  background-color: #e9ecef;
}

.btn-copy {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 6px 12px;
  font-size: 12px;
  transition: all 0.2s ease;
}

.btn-copy:hover:not(:disabled) {
  transform: translateY(-1px);
  box-shadow: 0 2px 4px rgba(0,0,0,0.2);
}

/* Responsive Design */
@media (max-width: 1024px) {
  .editor-content {
    flex-direction: column;
  }
  
  .left-panel,
  .right-panel {
    flex: none;
    height: 50vh;
  }
  
  .editor-header {
    flex-direction: column;
    gap: 15px;
    align-items: stretch;
  }
  
  .header-actions {
    justify-content: center;
    flex-wrap: wrap;
  }
}

@media (max-width: 768px) {
  .editor-header {
    padding: 15px;
  }
  
  .panel-header {
    padding: 10px 15px;
    flex-direction: column;
    gap: 10px;
    align-items: stretch;
  }
  
  .editor-controls,
  .preview-controls {
    justify-content: center;
  }
  
  .latex-editor {
    padding: 15px;
    font-size: 12px;
  }
}
</style>