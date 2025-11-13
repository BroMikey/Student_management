import { createRouter, createWebHistory } from 'vue-router'
import LoginView from '../views/LoginView.vue'
import StudentList from '../views/StudentList.vue'

const routes = [
  {
    path: '/',
    redirect: '/login'
  },
  {
    path: '/login',
    name: 'Login',
    component: LoginView
  },
  {
    path: '/students',
    name: 'Students',
    component: StudentList
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
