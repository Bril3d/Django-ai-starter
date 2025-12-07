<template>
    <div class="space-y-6 md:space-y-8 relative z-10 pt-16 md:pt-0 px-4 md:px-0">
        <!-- Header -->
        <header class="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 animate-fade-in">
            <div>
                <h2 class="text-2xl sm:text-3xl font-bold">
                    Welcome back<span class="hidden sm:inline">, {{ auth.user?.full_name?.split(' ')[0] || 'User' }}</span>! 👋
                </h2>
                <p class="text-slate-400 text-sm mt-1">Here's what's happening with your AI tools today.</p>
            </div>
            <div 
                class="px-4 py-2 rounded-full text-sm font-medium flex items-center gap-2 transition-all duration-300"
                :class="auth.user?.is_pro 
                    ? 'bg-gradient-to-r from-indigo-500/20 to-purple-500/20 text-indigo-300 border border-indigo-500/50 animate-glow' 
                    : 'bg-slate-800 text-slate-300 border border-slate-700'">
                <span class="w-2 h-2 rounded-full" :class="auth.user?.is_pro ? 'bg-green-400 animate-pulse' : 'bg-slate-500'"></span>
                {{ auth.user?.is_pro ? 'PRO PLAN' : 'FREE PLAN' }}
            </div>
        </header>

        <!-- Stats Cards -->
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 md:gap-6">
            <div class="glass card-hover p-6 rounded-2xl animate-fade-in-up" style="animation-delay: 100ms;">
                <div class="flex items-center justify-between mb-4">
                    <div class="p-3 bg-blue-500/20 rounded-xl">
                        <svg class="w-6 h-6 text-blue-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 8h10M7 12h4m1 8l-4-4H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-3l-4 4z" />
                        </svg>
                    </div>
                    <span class="text-xs text-slate-500">This month</span>
                </div>
                <div class="text-slate-400 text-sm mb-1">Tokens Used</div>
                <div class="text-3xl font-bold gradient-text">{{ formatNumber(auth.user?.tokens_used || 0) }}</div>
                <div class="mt-3 h-2 bg-slate-800 rounded-full overflow-hidden">
                    <div 
                        class="h-full bg-gradient-to-r from-blue-500 to-indigo-500 rounded-full transition-all duration-500"
                        :style="{ width: `${Math.min((auth.user?.tokens_used || 0) / 5000 * 100, 100)}%` }">
                    </div>
                </div>
                <p class="text-xs text-slate-500 mt-2">{{ auth.user?.is_pro ? 'Unlimited' : '5,000 limit' }}</p>
            </div>

            <div class="glass card-hover p-6 rounded-2xl animate-fade-in-up" style="animation-delay: 200ms;">
                <div class="flex items-center justify-between mb-4">
                    <div class="p-3 bg-purple-500/20 rounded-xl">
                        <svg class="w-6 h-6 text-purple-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z" />
                        </svg>
                    </div>
                    <span class="text-xs text-slate-500">This month</span>
                </div>
                <div class="text-slate-400 text-sm mb-1">Images Generated</div>
                <div class="text-3xl font-bold gradient-text">{{ auth.user?.images_generated || 0 }}</div>
                <div class="mt-3 h-2 bg-slate-800 rounded-full overflow-hidden">
                    <div 
                        class="h-full bg-gradient-to-r from-purple-500 to-pink-500 rounded-full transition-all duration-500"
                        :style="{ width: `${Math.min((auth.user?.images_generated || 0) / 5 * 100, 100)}%` }">
                    </div>
                </div>
                <p class="text-xs text-slate-500 mt-2">{{ auth.user?.is_pro ? 'Unlimited' : '5 limit' }}</p>
            </div>

            <div class="glass card-hover p-6 rounded-2xl relative overflow-hidden animate-fade-in-up sm:col-span-2 lg:col-span-1" style="animation-delay: 300ms;">
                <div class="relative z-10">
                    <div class="flex items-center justify-between mb-4">
                        <div class="p-3 bg-green-500/20 rounded-xl">
                            <svg class="w-6 h-6 text-green-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4M7.835 4.697a3.42 3.42 0 001.946-.806 3.42 3.42 0 014.438 0 3.42 3.42 0 001.946.806 3.42 3.42 0 013.138 3.138 3.42 3.42 0 00.806 1.946 3.42 3.42 0 010 4.438 3.42 3.42 0 00-.806 1.946 3.42 3.42 0 01-3.138 3.138 3.42 3.42 0 00-1.946.806 3.42 3.42 0 01-4.438 0 3.42 3.42 0 00-1.946-.806 3.42 3.42 0 01-3.138-3.138 3.42 3.42 0 00-.806-1.946 3.42 3.42 0 010-4.438 3.42 3.42 0 00.806-1.946 3.42 3.42 0 013.138-3.138z" />
                            </svg>
                        </div>
                    </div>
                    <div class="text-slate-400 text-sm mb-1">Subscription</div>
                    <div class="text-2xl font-bold mb-3">{{ auth.user?.is_pro ? 'Pro Active' : 'Free Tier' }}</div>
                    <router-link 
                        to="/pricing" 
                        class="inline-flex items-center gap-2 text-sm font-medium text-indigo-400 hover:text-indigo-300 transition group">
                        {{ auth.user?.is_pro ? 'Manage Plan' : 'Upgrade to Pro' }}
                        <svg class="w-4 h-4 transition-transform group-hover:translate-x-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
                        </svg>
                    </router-link>
                </div>
                <div class="absolute right-0 top-0 h-full w-1/2 bg-gradient-to-l from-green-500/10 to-transparent"></div>
            </div>
        </div>

        <!-- Quick Actions -->
        <section class="animate-fade-in-up" style="animation-delay: 400ms;">
            <h3 class="text-lg sm:text-xl font-semibold mb-4 flex items-center gap-2">
                <span>Quick Actions</span>
                <span class="w-2 h-2 bg-green-400 rounded-full animate-pulse"></span>
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                <router-link to="/chat" class="group glass-hover p-6 rounded-2xl flex items-center gap-4 card-hover">
                    <div class="p-4 bg-indigo-500/20 rounded-xl text-indigo-400 transition-transform group-hover:scale-110 group-hover:rotate-3">
                        <svg class="h-8 w-8" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z" />
                        </svg>
                    </div>
                    <div class="flex-1">
                        <div class="font-semibold text-lg group-hover:text-indigo-400 transition">Start Chat</div>
                        <div class="text-sm text-slate-400">Ask anything, get instant answers</div>
                    </div>
                    <svg class="w-5 h-5 text-slate-500 group-hover:text-indigo-400 transition-all group-hover:translate-x-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
                    </svg>
                </router-link>

                <router-link to="/images" class="group glass-hover p-6 rounded-2xl flex items-center gap-4 card-hover">
                    <div class="p-4 bg-purple-500/20 rounded-xl text-purple-400 transition-transform group-hover:scale-110 group-hover:-rotate-3">
                        <svg class="h-8 w-8" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z" />
                        </svg>
                    </div>
                    <div class="flex-1">
                        <div class="font-semibold text-lg group-hover:text-purple-400 transition">Generate Images</div>
                        <div class="text-sm text-slate-400">Turn text into vivid artwork</div>
                    </div>
                    <svg class="w-5 h-5 text-slate-500 group-hover:text-purple-400 transition-all group-hover:translate-x-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
                    </svg>
                </router-link>
            </div>
        </section>
    </div>
</template>

<script setup>
import { useAuthStore } from '../stores/auth';
const auth = useAuthStore();

const formatNumber = (num) => {
    if (num >= 1000) return (num / 1000).toFixed(1) + 'k';
    return num.toString();
};
</script>
