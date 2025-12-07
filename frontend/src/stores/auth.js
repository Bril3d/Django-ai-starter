
import { defineStore } from 'pinia';
import api from '../axios';

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: null,
    token: localStorage.getItem('access_token') || null,
    isAuthenticated: !!localStorage.getItem('access_token'),
  }),
  actions: {
    async login(email, password) {
      const { data } = await api.post('/auth/token/', { email, password });
      this.setToken(data);
      await this.fetchUser();
    },
    async register(userData) {
      await api.post('/auth/register/', userData);
      await this.login(userData.email, userData.password);
    },
    async fetchUser() {
      try {
        const { data } = await api.get('/auth/me/');
        this.user = data;
        this.isAuthenticated = true;
      } catch (e) {
        this.logout();
      }
    },
    setToken(tokenData) {
      this.token = tokenData.access;
      localStorage.setItem('access_token', tokenData.access);
      localStorage.setItem('refresh_token', tokenData.refresh);
      this.isAuthenticated = true;
    },
    logout() {
      this.user = null;
      this.token = null;
      this.isAuthenticated = false;
      localStorage.removeItem('access_token');
      localStorage.removeItem('refresh_token');
    }
  }
});
