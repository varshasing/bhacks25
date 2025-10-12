<template>
  <div id="app">
    <nav class="main-nav" v-if="showNav">
      <router-link to="/" class="nav-brand">
        <span class="brand-icon">🚀</span>
        <h2>LaunchPad</h2>
      </router-link>
      <div class="nav-links">
        <router-link to="/builder" class="nav-link" :class="{ active: $route.path === '/builder' }">
          Resume Builder
        </router-link>
        <router-link to="/feedback" class="nav-link" :class="{ active: $route.path === '/feedback' }">
          Resume Feedback
        </router-link>
        <router-link to="/latex" class="nav-link" :class="{ active: $route.path === '/latex' }">
          LaTeX Editor
        </router-link>
      </div>
    </nav>
    <main class="main-content" :class="{ 'no-nav': !showNav }">
      <router-view />
    </main>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()
const showNav = computed(() => route.path !== '/')
</script>

<style>
/* Global styles */
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  background-color: #f5f5f5;
}

#app {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.main-nav {
  background: white;
  border-bottom: 1px solid #e0e0e0;
  padding: 0 20px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  height: 60px;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
  position: sticky;
  top: 0;
  z-index: 100;
}

.nav-brand {
  display: flex;
  align-items: center;
  gap: 8px;
  text-decoration: none;
  transition: transform 0.2s;
}

.nav-brand:hover {
  transform: scale(1.05);
}

.brand-icon {
  font-size: 1.5em;
}

.nav-brand h2 {
  color: #333;
  font-size: 1.4em;
  font-weight: 600;
  margin: 0;
}

.nav-links {
  display: flex;
  gap: 20px;
}

.nav-link {
  text-decoration: none;
  color: #666;
  font-weight: 500;
  padding: 8px 16px;
  border-radius: 4px;
  transition: all 0.2s;
}

.nav-link:hover {
  color: #007bff;
  background-color: #f8f9fa;
}

.nav-link.active {
  color: #007bff;
  background-color: #e3f2fd;
}

.main-content {
  flex: 1;
  min-height: calc(100vh - 60px);
}

.main-content.no-nav {
  min-height: 100vh;
}

/* Responsive navigation */
@media (max-width: 768px) {
  .main-nav {
    flex-direction: column;
    height: auto;
    padding: 15px;
    gap: 15px;
  }
  
  .nav-links {
    width: 100%;
    justify-content: center;
  }
  
  .main-content {
    min-height: calc(100vh - 90px);
  }
}
</style>