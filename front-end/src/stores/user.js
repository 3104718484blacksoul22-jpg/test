import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

const TOKEN_KEY = 'smart_home_token'
const USER_INFO_KEY = 'smart_home_user'

export const useUserStore = defineStore('user', () => {
  // State
  const token = ref(localStorage.getItem(TOKEN_KEY) || '')
  const userInfo = ref(JSON.parse(localStorage.getItem(USER_INFO_KEY)) || null)
  
  // Getters
  const isLoggedIn = computed(() => !!token.value)
  const getToken = computed(() => token.value)
  const getUserInfo = computed(() => userInfo.value)
  
  // Actions
  function setToken(newToken) {
    token.value = newToken
    localStorage.setItem(TOKEN_KEY, newToken)
  }
  
  function setUserInfo(info) {
    userInfo.value = info
    localStorage.setItem(USER_INFO_KEY, JSON.stringify(info))
  }
  
  function logout() {
    token.value = ''
    userInfo.value = null
    localStorage.removeItem(TOKEN_KEY)
    localStorage.removeItem(USER_INFO_KEY)
  }
  
  return {
    token,
    userInfo,
    isLoggedIn,
    getToken,
    getUserInfo,
    setToken,
    setUserInfo,
    logout
  }
})