<template>
  <div class="chart-card">
    <div class="chart-header">
      <span class="chart-title">{{ title }}</span>
      <div class="chart-actions" v-if="actions.length > 0">
        <el-button
          v-for="action in actions"
          :key="action.key"
          type="text"
          @click="action.handler"
        >
          {{ action.label }}
        </el-button>
      </div>
    </div>
    <div class="chart-body">
      <slot></slot>
    </div>
  </div>
</template>

<script setup>
import { defineProps } from 'vue'

const props = defineProps({
  title: {
    type: String,
    required: true
  },
  actions: {
    type: Array,
    default: () => []
  }
})
</script>

<style scoped>
.chart-card {
  background: #fff;
  border-radius: 8px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
  padding: 20px;
}

.chart-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.chart-title {
  font-size: 16px;
  font-weight: 500;
  color: #303133;
}

.chart-actions {
  display: flex;
  gap: 10px;
}

.chart-body {
  width: 100%;
  height: 300px;
}
</style>