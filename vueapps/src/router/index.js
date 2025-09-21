import Vue from 'vue';
import VueRouter from 'vue-router';
import Home from '@/Home.vue';
import user from './user/index.js';
import manage from './manage/index.js';
import system from './system/index.js';

import auth from './guard/auth.js';

Vue.use(VueRouter);

const router = new VueRouter({
  mode: 'history',
  base: process.env.BASE_URL,
  routes: [
    // ユーザーログイン画面
    {
      name: 'Login',
      path: '/login',
      component: () => import('@/views/Login.vue'),
    },

    // ユーザーログインエラー画面
    {
      name: 'LoginError',
      path: '/LoginError',
      component: () => import('@/views/LoginError.vue'),
    },

    // ユーザーログアウト画面
    {
      name: 'Logout',
      path: '/Logout',
      component: () => import('@/views/Logout.vue'),
    },

    // 一般ユーザー用ルーティング
    {
      path: '/',
      component: Home,
      children: user,
      beforeEnter: auth,
    },

    // 管理者ユーザー用ルーティング
    {
      path: '/manage',
      component: Home,
      children: manage,
      beforeEnter: auth,
    },

    // システムユーザー用ルーティング
    {
      path: '/system',
      component: Home,
      children: system,
      beforeEnter: auth,
    },
  ],

  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) {
      return savedPosition;
    } else {
      return { x: 0, y: 0 };
    }
  },
});

export default router;
