import { ref, computed } from 'vue'
import { authAPI, usersAPI } from '@/services/api'

// Global state - shared across all components
const user = ref(null)
const token = ref(localStorage.getItem('access_token'))

export function useAuth() {
  const isAuthenticated = computed(() => !!token.value && !!user.value)

  async function login(credentials) {
    try {
      const response = await authAPI.login(credentials)
      token.value = response.access_token
      localStorage.setItem('access_token', response.access_token)
      await fetchCurrentUser()
      return { success: true }
    } catch (error) {
      return {
        success: false,
        error: error.response?.data?.detail || 'Помилка входу'
      }
    }
  }

  async function register(data) {
    try {
      await authAPI.register(data)
      // Auto-login після реєстрації
      return await login({
        username: data.username,
        password: data.password
      })
    } catch (error) {
      return {
        success: false,
        error: error.response?.data?.detail || 'Помилка реєстрації'
      }
    }
  }

  function logout() {
    token.value = null
    user.value = null
    localStorage.removeItem('access_token')
  }

  async function fetchCurrentUser() {
    if (token.value) {
      try {
        user.value = await usersAPI.getMe()
      } catch (error) {
        // Token invalid or expired
        logout()
      }
    }
  }

  // Initialize user on first load if token exists
  if (token.value && !user.value) {
    fetchCurrentUser()
  }

  return {
    user,
    token,
    isAuthenticated,
    login,
    register,
    logout,
    fetchCurrentUser
  }
}
