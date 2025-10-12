import { createRouter, createWebHistory } from 'vue-router'
import LandingPage from '../components/LandingPage.vue'
import ResumeBuilder from '../views/ResumeBuilder.vue'
import LaTeXEditor from '../components/LaTeXEditor.vue'
import FeedbackView from '../views/FeedbackView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'LandingPage',
      component: LandingPage
    },
    {
      path: '/builder',
      name: 'ResumeBuilder',
      component: ResumeBuilder
    },
    {
      path: '/latex',
      name: 'LaTeXEditor',
      component: LaTeXEditor
    },
    {
      path: '/feedback',
      name: 'FeedbackView',
      component: FeedbackView
    }
  ],
})

export default router
