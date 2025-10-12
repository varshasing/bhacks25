<template>
  <div id="app">
    <h1 class="app-title">Interactive Resume Builder</h1>
    <ResumeBuilder />
  </div>
</template>

<script setup>
import ResumeBuilder from './components/sections/ResumeBuilder.vue'
</script>

<style>
#app {
  font-family: 'Gill Sans', sans-serif;
  background-color: #f7f7f7;
  min-height: 100vh;
  padding: 20px;
}

.app-title {
  text-align: center;
  font-size: 2em;
  margin-bottom: 30px;
  color: #333;
}
</style>
