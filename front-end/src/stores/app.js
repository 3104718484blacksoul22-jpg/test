import { defineStore } from 'pinia'

export const useAppStore = defineStore('app', {
  state: () => ({
    sidebar: {
      opened: true,
      withoutAnimation: false
    },
    device: 'desktop',
    theme: 'light',
    size: 'default'
  }),
  
  getters: {
    getSidebarOpened: (state) => state.sidebar.opened,
    getDevice: (state) => state.device,
    getTheme: (state) => state.theme,
    getSize: (state) => state.size
  },
  
  actions: {
    toggleSidebar() {
      this.sidebar.opened = !this.sidebar.opened
      this.sidebar.withoutAnimation = false
    },
    
    closeSidebar() {
      this.sidebar.opened = false
      this.sidebar.withoutAnimation = true
    },
    
    setDevice(device) {
      this.device = device
    },
    
    setTheme(theme) {
      this.theme = theme
    },
    
    setSize(size) {
      this.size = size
    }
  }
})