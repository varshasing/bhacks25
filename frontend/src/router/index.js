import { createRouter, createWebHistory } from 'vue-router'
import ResumeBuilder from '../views/ResumeBuilder.vue'
import LaTeXEditor from '../components/LaTeXEditor.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'ResumeBuilder',
      component: ResumeBuilder
    },
    {
      path: '/latex',
      name: 'LaTeXEditor',
      component: LaTeXEditor
    }
  ],
})

export default router
