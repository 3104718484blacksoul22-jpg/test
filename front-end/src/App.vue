<template>
  <div class="app-container">
    <router-view v-if="$route.meta.requiresAuth" />
    <router-view v-else />
  </div>
</template>

<script setup>
// App组件
</script>

<style scoped>
.app-container {
  min-height: 100vh;
  background-color: #f5f7fa;
}
</style>