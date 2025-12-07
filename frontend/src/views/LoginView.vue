
<template>
    <div class="min-h-screen flex items-center justify-center px-4">
        <div class="glass p-8 rounded-xl w-full max-w-md">
            <h2 class="text-2xl font-bold mb-6 text-center">Login</h2>
            <form @submit.prevent="handleLogin" class="space-y-4">
                <div>
                    <label class="block text-sm font-medium mb-1">Email</label>
                    <input v-model="email" type="email" class="w-full bg-slate-800 border-slate-700 rounded-lg p-2 focus:ring-2 focus:ring-indigo-500" required>
                </div>
                <div>
                    <label class="block text-sm font-medium mb-1">Password</label>
                    <input v-model="password" type="password" class="w-full bg-slate-800 border-slate-700 rounded-lg p-2 focus:ring-2 focus:ring-indigo-500" required>
                </div>
                <button type="submit" class="w-full bg-indigo-600 py-2 rounded-lg hover:bg-indigo-500 transition">
                    Login
                </button>
                <div v-if="error" class="text-red-400 text-sm text-center">{{ error }}</div>
            </form>
            <p class="mt-4 text-center text-sm text-slate-400">
                Don't have an account? <router-link to="/register" class="text-indigo-400">Register</router-link>
            </p>
        </div>
    </div>
</template>

<script setup>
import { ref } from 'vue';
import { useAuthStore } from '../stores/auth';
import { useRouter } from 'vue-router';

const auth = useAuthStore();
const router = useRouter();
const email = ref('');
const password = ref('');
const error = ref('');

const handleLogin = async () => {
    try {
        await auth.login(email.value, password.value);
        router.push('/dashboard');
    } catch (e) {
        error.value = 'Invalid credentials';
    }
};
</script>
