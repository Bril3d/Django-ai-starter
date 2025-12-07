<template>
    <div class="min-h-screen bg-slate-950 flex flex-col items-center justify-center text-center px-4 sm:px-6 lg:px-8 relative overflow-hidden">
        <!-- Animated Background Orbs -->
        <div class="absolute inset-0 overflow-hidden pointer-events-none">
            <div class="absolute top-1/4 left-1/4 w-64 h-64 sm:w-96 sm:h-96 bg-indigo-500/20 rounded-full blur-3xl animate-float"></div>
            <div class="absolute bottom-1/4 right-1/4 w-64 h-64 sm:w-96 sm:h-96 bg-purple-500/20 rounded-full blur-3xl animate-float delay-200"></div>
            <div class="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-48 h-48 sm:w-72 sm:h-72 bg-pink-500/10 rounded-full blur-3xl animate-pulse-slow"></div>
        </div>

        <!-- Content -->
        <div class="relative z-10 max-w-4xl mx-auto">
            <!-- Badge -->
            <div class="inline-flex items-center px-4 py-2 rounded-full bg-indigo-500/10 border border-indigo-500/30 text-indigo-300 text-sm mb-8 animate-fade-in-down">
                <span class="w-2 h-2 bg-green-400 rounded-full mr-2 animate-pulse"></span>
                Powered by Gemini AI
            </div>

            <!-- Main Heading -->
            <h1 class="text-4xl sm:text-5xl md:text-6xl lg:text-7xl font-bold mb-6 animate-fade-in-up">
                <span class="gradient-text">Supercharge</span>
                <br class="sm:hidden" />
                <span class="text-white"> your workflow</span>
                <br />
                <span class="text-white">with </span>
                <span class="gradient-text">AI</span>
            </h1>

            <!-- Subtitle -->
            <p class="text-base sm:text-lg md:text-xl text-slate-400 mb-10 max-w-2xl mx-auto animate-fade-in-up delay-100">
                Access state-of-the-art AI Chat and Image Generation tools in one simple, beautiful platform. Start for free.
            </p>

            <!-- CTA Buttons -->
            <div class="flex flex-col sm:flex-row items-center justify-center gap-4 animate-fade-in-up delay-200">
                <router-link 
                    to="/register" 
                    class="w-full sm:w-auto px-8 py-3 bg-gradient-to-r from-indigo-600 to-purple-600 rounded-lg font-semibold 
                           hover:from-indigo-500 hover:to-purple-500 transition-all duration-300 
                           shadow-lg hover:shadow-indigo-500/30 hover:scale-105 transform">
                    Get Started Free
                </router-link>
                <router-link 
                    to="/login" 
                    class="w-full sm:w-auto px-8 py-3 glass-hover rounded-lg font-semibold">
                    Login
                </router-link>
            </div>

            <!-- Feature Pills -->
            <div class="mt-16 flex flex-wrap justify-center gap-3 animate-fade-in delay-300">
                <div class="px-4 py-2 glass rounded-full text-sm text-slate-300">
                    <span class="mr-2">💬</span> AI Chat
                </div>
                <div class="px-4 py-2 glass rounded-full text-sm text-slate-300">
                    <span class="mr-2">🎨</span> Image Generation
                </div>
                <div class="px-4 py-2 glass rounded-full text-sm text-slate-300">
                    <span class="mr-2">⚡</span> Lightning Fast
                </div>
                <div class="px-4 py-2 glass rounded-full text-sm text-slate-300">
                    <span class="mr-2">🔒</span> Secure
                </div>
            </div>
        </div>

        <!-- Scroll Indicator (Desktop) -->
        <div class="absolute bottom-8 left-1/2 -translate-x-1/2 hidden md:flex flex-col items-center text-slate-500 animate-bounce">
            <span class="text-xs mb-2">Scroll</span>
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 14l-7 7m0 0l-7-7m7 7V3"></path>
            </svg>
        </div>
    </div>
</template>

<style scoped>
.delay-100 { animation-delay: 100ms; }
.delay-200 { animation-delay: 200ms; }
.delay-300 { animation-delay: 300ms; }
</style>
