
<template>
    <div class="max-w-2xl mx-auto relative z-10">
        <h2 class="text-2xl font-bold mb-6">Settings</h2>
        
        <div class="glass p-8 rounded-xl space-y-8">
            <!-- Profile Info -->
            <section>
                <h3 class="text-lg font-semibold mb-4">Profile Information</h3>
                <div class="grid grid-cols-1 gap-4">
                    <div>
                        <label class="block text-sm font-medium mb-1">Full Name</label>
                        <input v-model="form.full_name" type="text" class="w-full bg-slate-800 border-slate-700 rounded-lg p-2">
                    </div>
                    <div>
                        <label class="block text-sm font-medium mb-1">Email</label>
                        <input v-model="form.email" type="email" class="w-full bg-slate-800 border-slate-700 rounded-lg p-2" disabled>
                        <p class="text-xs text-slate-500 mt-1">Email cannot be changed directly.</p>
                    </div>
                </div>
                <button @click="updateProfile" class="mt-4 px-4 py-2 bg-indigo-600 rounded-lg hover:bg-indigo-500 transition">
                    Save Changes
                </button>
            </section>

            <hr class="border-slate-700">

            <!-- Danger Zone -->
            <section>
                <h3 class="text-lg font-semibold mb-4 text-red-400">Danger Zone</h3>
                <p class="text-slate-400 text-sm mb-4">Once you delete your account, there is no going back. Please be certain.</p>
                <button class="px-4 py-2 border border-red-500 text-red-400 rounded-lg hover:bg-red-500/10 transition">
                    Delete Account
                </button>
            </section>
        </div>
    </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useAuthStore } from '../stores/auth';
import api from '../axios';

const auth = useAuthStore();
const form = ref({
    full_name: '',
    email: ''
});

onMounted(() => {
    if (auth.user) {
        form.value.full_name = auth.user.full_name;
        form.value.email = auth.user.email;
    }
});

const updateProfile = async () => {
    try {
        await api.patch('/auth/me/', { full_name: form.value.full_name });
        alert('Profile updated');
        await auth.fetchUser();
    } catch (e) {
        alert('Error updating profile');
    }
};
</script>
