
<template>
    <div class="h-[calc(100vh-6rem)] flex flex-col relative z-10">
        <header class="flex-none mb-4">
            <h2 class="text-2xl font-bold">AI Chat</h2>
            <p class="text-slate-400 text-sm">Powered by Gemini</p>
        </header>

        <!-- Chat History -->
        <div class="flex-1 overflow-y-auto space-y-4 mb-4 pr-2 scrollbar-hide" ref="chatContainer">
            <div v-for="(msg, index) in messages" :key="index" 
                class="flex" :class="msg.role === 'user' ? 'justify-end' : 'justify-start'">
                <div class="max-w-[80%] rounded-xl p-4" 
                    :class="msg.role === 'user' ? 'bg-indigo-600' : 'glass'">
                    <div v-if="msg.role === 'assistant'" v-html="renderMarkdown(msg.content)" class="prose prose-invert prose-sm"></div>
                    <div v-else>{{ msg.content }}</div>
                </div>
            </div>
            <div v-if="loading" class="flex justify-start">
                 <div class="glass max-w-[80%] rounded-xl p-4 flex items-center space-x-2">
                    <div class="w-2 h-2 bg-slate-400 rounded-full animate-bounce"></div>
                    <div class="w-2 h-2 bg-slate-400 rounded-full animate-bounce delay-75"></div>
                    <div class="w-2 h-2 bg-slate-400 rounded-full animate-bounce delay-150"></div>
                 </div>
            </div>
        </div>

        <!-- Input Area -->
        <div class="flex-none">
            <form @submit.prevent="sendMessage" class="relative">
                <input v-model="userInput" 
                    type="text" 
                    placeholder="Type your message..." 
                    class="w-full bg-slate-800/50 border border-slate-700 rounded-xl py-4 pl-4 pr-12 focus:ring-2 focus:ring-indigo-500 focus:outline-none backdrop-blur-sm"
                    :disabled="loading"
                >
                <button type="submit" 
                    class="absolute right-2 top-2 p-2 bg-indigo-600 rounded-lg hover:bg-indigo-500 transition disabled:opacity-50"
                    :disabled="loading || !userInput.trim()">
                    <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" viewBox="0 0 20 20" fill="currentColor">
                        <path d="M10.894 2.553a1 1 0 00-1.788 0l-7 14a1 1 0 001.169 1.409l5-1.429A1 1 0 009 15.571V11a1 1 0 112 0v4.571a1 1 0 00.725.962l5 1.428a1 1 0 001.17-1.408l-7-14z" />
                    </svg>
                </button>
            </form>
        </div>
    </div>
</template>

<script setup>
import { ref, nextTick, watch } from 'vue';
import { marked } from 'marked';
import { useAuthStore } from '../stores/auth';
const auth = useAuthStore();
const userInput = ref('');
const messages = ref([]);
const loading = ref(false);
const chatContainer = ref(null);

const renderMarkdown = (text) => marked(text);

const scrollToBottom = async () => {
    await nextTick();
    if (chatContainer.value) {
        chatContainer.value.scrollTop = chatContainer.value.scrollHeight;
    }
};

const sendMessage = async () => {
    if (!userInput.value.trim()) return;

    const text = userInput.value;
    userInput.value = '';
    messages.value.push({ role: 'user', content: text });
    await scrollToBottom();

    loading.value = true;
    
    // Prepare history
    const payload = messages.value.map(m => ({ role: m.role, content: m.content }));

    try {
        const token = localStorage.getItem('access_token');
        const response = await fetch('http://localhost:8000/api/ai/chat/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${token}`
            },
            body: JSON.stringify({ messages: payload })
        });

        if (!response.ok) throw new Error('Failed');

        // Stream handling
        const reader = response.body.getReader();
        const decoder = new TextDecoder();
        
        messages.value.push({ role: 'assistant', content: '' });
        const assistantMsgIndex = messages.value.length - 1;

        while (true) {
            const { done, value } = await reader.read();
            if (done) break;
            const chunk = decoder.decode(value);
            messages.value[assistantMsgIndex].content += chunk;
            scrollToBottom();
        }

    } catch (e) {
        messages.value.push({ role: 'assistant', content: 'Error: Could not fetch response. Check your plan.' });
    } finally {
        loading.value = false;
        scrollToBottom();
    }
};
</script>
