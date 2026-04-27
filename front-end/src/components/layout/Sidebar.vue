<template>
  <div class="sidebar" :class="{ 'sidebar-closed': !isSidebarOpened }">
    <el-menu
      :default-active="activeMenu"
      class="el-menu-vertical-demo"
      @select="handleMenuSelect"
      background-color="#304156"
      text-color="#bfcbd9"
      active-text-color="#409eff"
    >
      <el-menu-item index="/dashboard">
        <el-icon><House /></el-icon>
        <span>仪表盘</span>
      </el-menu-item>
      <el-menu-item index="/history">
        <el-icon><DataAnalysis /></el-icon>
        <span>历史数据</span>
      </el-menu-item>
      <el-menu-item index="/prediction">
        <el-icon><TrendCharts /></el-icon>
        <span>能耗预测</span>
      </el-menu-item>
      <el-menu-item index="/data">
        <el-icon><Document /></el-icon>
        <span>数据管理</span>
      </el-menu-item>
      <el-menu-item index="/model">
        <el-icon><Operation /></el-icon>
        <span>模型管理</span>
      </el-menu-item>
      <el-menu-item index="/settings">
        <el-icon><Setting /></el-icon>
        <span>系统设置</span>
      </el-menu-item>
      <el-menu-item index="/profile">
        <el-icon><User /></el-icon>
        <span>个人信息</span>
      </el-menu-item>
    </el-menu>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRouter } from 'vue-router'
import { useAppStore } from '../../stores/app'

const router = useRouter()
const appStore = useAppStore()

const isSidebarOpened = computed(() => appStore.getSidebarOpened)

const activeMenu = computed(() => {
  return router.currentRoute.value.path
})

const handleMenuSelect = (key) => {
  router.push(key)
}
</script>

<style scoped>
.sidebar {
  height: calc(100vh - 60px);
  overflow-y: auto;
  transition: width 0.3s;
}

.sidebar-closed {
  width: 64px !important;
}

.sidebar-closed .el-menu-item__title {
  display: none;
}

.el-menu-vertical-demo:not(.el-menu--collapse) {
  width: 200px;
}

.el-menu {
  border-right: none;
}
</style>