<template>
  <div v-if="auth.isAuthenticated && !$route.meta.guest" class="flex min-h-screen bg-slate-950 text-white font-sans">
      <Sidebar />
      <main class="flex-1 overflow-auto p-4 md:p-8 relative">
          <!-- Ambient Background -->
          <div class="absolute inset-0 bg-gradient-to-br from-indigo-500/10 via-purple-500/10 to-transparent pointer-events-none"></div>
          <router-view v-slot="{ Component }">
              <transition name="page" mode="out-in">
                  <component :is="Component" />
              </transition>
          </router-view>
      </main>
  </div>
  <div v-else class="min-h-screen bg-slate-950 text-white font-sans">
      <router-view v-slot="{ Component }">
          <transition name="page" mode="out-in">
              <component :is="Component" />
          </transition>
      </router-view>
  </div>
</template>

<script setup>
import { useAuthStore } from './stores/auth';
import Sidebar from './components/Sidebar.vue';
import { useRoute } from 'vue-router';

const auth = useAuthStore();
</script>

<style>
.page-enter-active,
.page-leave-active {
    transition: opacity 0.2s ease, transform 0.2s ease;
}

.page-enter-from {
    opacity: 0;
    transform: translateY(10px);
}

.page-leave-to {
    opacity: 0;
    transform: translateY(-10px);
}
</style>
