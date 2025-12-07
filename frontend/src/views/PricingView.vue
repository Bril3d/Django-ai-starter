
<template>
    <div class="max-w-4xl mx-auto py-10 relative z-10">
        <h2 class="text-3xl font-bold text-center mb-4">Choose your plan</h2>
        <p class="text-center text-slate-400 mb-10">Unlock the full power of AI with our Pro plan.</p>
        
        <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
            <!-- Free Plan -->
            <div class="glass p-8 rounded-xl flex flex-col">
                <h3 class="text-xl font-bold">Free Starter</h3>
                <div class="text-3xl font-bold mt-4">$0 <span class="text-sm font-normal text-slate-400">/mo</span></div>
                <ul class="mt-6 space-y-3 flex-1">
                    <li class="flex items-center text-slate-300">
                        <svg class="h-5 w-5 text-green-400 mr-2" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/></svg>
                        5,000 Tokens / mo
                    </li>
                    <li class="flex items-center text-slate-300">
                        <svg class="h-5 w-5 text-green-400 mr-2" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/></svg>
                        5 Images / mo
                    </li>
                    <li class="flex items-center text-slate-300">
                        <svg class="h-5 w-5 text-green-400 mr-2" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/></svg>
                        Standard Support
                    </li>
                </ul>
                <button class="mt-8 w-full py-2 bg-slate-800 rounded-lg text-slate-400 cursor-not-allowed">Current Plan</button>
            </div>

            <!-- Pro Plan -->
            <div class="glass p-8 rounded-xl border-indigo-500/50 relative flex flex-col">
                <div class="absolute top-0 right-0 bg-indigo-500 text-xs px-2 py-1 rounded-bl-lg rounded-tr-lg">POPULAR</div>
                <h3 class="text-xl font-bold">Pro Unlimited</h3>
                <div class="text-3xl font-bold mt-4">$29 <span class="text-sm font-normal text-slate-400">/mo</span></div>
                <ul class="mt-6 space-y-3 flex-1">
                     <li class="flex items-center text-slate-300">
                        <svg class="h-5 w-5 text-indigo-400 mr-2" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/></svg>
                        Unlimited Tokens
                    </li>
                    <li class="flex items-center text-slate-300">
                        <svg class="h-5 w-5 text-indigo-400 mr-2" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/></svg>
                        Unlimited Images
                    </li>
                     <li class="flex items-center text-slate-300">
                        <svg class="h-5 w-5 text-indigo-400 mr-2" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/></svg>
                        Faster Processing
                    </li>
                </ul>
                <button @click="subscribe" class="mt-8 w-full py-2 bg-gradient-to-r from-indigo-600 to-purple-600 rounded-lg hover:opacity-90 transition font-semibold">
                    {{ loading ? 'Processing...' : 'Upgrade Now' }}
                </button>
            </div>
        </div>
    </div>
</template>

<script setup>
import { ref } from 'vue';
import api from '../axios';

const loading = ref(false);

const subscribe = async () => {
    loading.value = true;
    try {
        const { data } = await api.post('/payments/create-checkout-session/', {
            price_id: 'price_1SbWHRJFC5JxN9BqIXtJvcLo' // Replace with real price ID
        });
        window.location.href = data.url;
    } catch (e) {
        alert('Failed to start checkout');
    } finally {
        loading.value = false;
    }
}
</script>
