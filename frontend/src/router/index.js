import { createRouter, createWebHistory } from 'vue-router';
import Login from '../views/Login.vue';
import Register from '../views/Register.vue';
import Home from '../views/Home.vue';
import Source from '../views/Source.vue';
import Budget from '../views/Budget.vue';

const routes = [
  {
    path: '/',
    redirect: '/login'
  },
  {
    path: '/login',
    name: 'Login',
    component: Login
  },
  {
    path: '/register',
    name: 'Register',
    component: Register
  },
  {
    path: '/home',
    name: 'Home',
    component: Home,
    meta: { requiresAuth: true }
  },
  {
    path: '/budget',
    name: 'Budget',
    component: Budget
  },
  {
    path: '/source',
    name: 'Source',
    component: Source,
    meta: { requiresAuth: true }
  },
  // Add a catch-all route to redirect to login
  {
    path: '/:pathMatch(.*)*',
    redirect: '/login'
  }
];

const router = createRouter({
  history: createWebHistory(),
  routes
});

// Navigation guard to check authentication
// This is a simple example - in a real app, you would check for a valid token
router.beforeEach((to, from, next) => {
  // For demo purposes, we'll simulate authentication
  // In a real app, you would check if the user is authenticated
  const isAuthenticated = localStorage.getItem('isAuthenticated') === 'true';
  if (to.meta.requiresAuth && !isAuthenticated) {
    // If the route requires auth and user is not authenticated, redirect to login
    next('/login');
  } else if ((to.path === '/login' || to.path === '/register') && isAuthenticated) {
    // If user is already authenticated and tries to access login/register, redirect to home
    next('/home');
  } else {
    // Otherwise proceed as normal
    next();
  }
});

export default router;