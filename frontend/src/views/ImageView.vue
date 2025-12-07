
<template>
    <div class="h-[calc(100vh-6rem)] flex flex-col relative z-10">
        <header class="flex-none mb-6">
            <h2 class="text-2xl font-bold">Image Generator</h2>
            <p class="text-slate-400 text-sm">Create stunning visuals with DALL-E 3</p>
        </header>

        <div class="flex-1 flex flex-col md:flex-row gap-6">
            <!-- Controls -->
            <div class="w-full md:w-1/3 space-y-6">
                <div class="glass p-6 rounded-xl">
                    <label class="block text-sm font-medium mb-2">Prompt</label>
                    <textarea v-model="prompt" 
                        class="w-full bg-slate-800 border-slate-700 rounded-lg p-3 h-32 resize-none focus:ring-2 focus:ring-purple-500 mb-4"
                        placeholder="A cyberpunk city in the rain..."
                    ></textarea>

                    <label class="block text-sm font-medium mb-2">Size</label>
                    <select v-model="size" class="w-full bg-slate-800 border-slate-700 rounded-lg p-2 mb-6">
                        <option value="1024x1024">Square (1024x1024)</option>
                        <option value="1024x1792">Portrait (1024x1792)</option>
                        <option value="1792x1024">Landscape (1792x1024)</option>
                    </select>

                    <button @click="generateImage" 
                        class="w-full py-3 bg-gradient-to-r from-purple-600 to-indigo-600 rounded-lg font-bold hover:opacity-90 transition disabled:opacity-50"
                        :disabled="loading || !prompt">
                        {{ loading ? 'Generating...' : 'Generate' }}
                    </button>
                    <p class="text-xs text-slate-500 mt-2 text-center">Cost: 1 Image Credit</p>
                </div>
            </div>

            <!-- Preview -->
            <div class="flex-1 glass rounded-xl flex items-center justify-center p-4 relative overflow-hidden min-h-[400px]">
                <div v-if="!resultUrl && !loading" class="text-slate-500 text-center">
                    <svg class="w-16 h-16 mx-auto mb-2 opacity-20" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z"/></svg>
                    <p>Enter a prompt to generate art</p>
                </div>
                
                <div v-if="loading" class="text-center">
                    <div class="w-12 h-12 border-4 border-purple-500 border-t-transparent rounded-full animate-spin mx-auto mb-4"></div>
                    <p class="text-purple-400 animate-pulse">Dreaming up your image...</p>
                </div>

                <img v-if="resultUrl && !loading" :src="resultUrl" class="max-w-full max-h-full rounded shadow-lg" />
                
                <a v-if="resultUrl && !loading" :href="resultUrl" download target="_blank" class="absolute bottom-4 right-4 bg-slate-900/80 p-2 rounded-lg hover:bg-slate-900 text-white">
                    <svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4" />
                    </svg>
                </a>
            </div>
        </div>
    </div>
</template>

<script setup>
import { ref } from 'vue';
import api from '../axios';

const prompt = ref('');
const size = ref('1024x1024');
const loading = ref(false);
const resultUrl = ref(null);

const generateImage = async () => {
    loading.value = true;
    resultUrl.value = null;
    try {
        const { data } = await api.post('/ai/image/', {
            prompt: prompt.value,
            size: size.value
        });
        resultUrl.value = data.url;
    } catch (e) {
        alert('Generation failed:' + e.response?.data?.error || 'Unknown error');
    } finally {
        loading.value = false;
    }
};
</script>
