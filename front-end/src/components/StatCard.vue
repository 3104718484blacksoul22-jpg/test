<template>
  <div class="stat-card" :style="{ borderColor: color }">
    <div class="stat-header">
      <span class="stat-title">{{ title }}</span>
      <el-icon class="stat-icon" :style="{ color: color }">
        <component :is="icon" />
      </el-icon>
    </div>
    <div class="stat-body">
      <div class="stat-value">{{ value }}</div>
      <div class="stat-unit">{{ unit }}</div>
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
  value: {
    type: [String, Number],
    required: true
  },
  unit: {
    type: String,
    default: ''
  },
  icon: {
    type: Object,
    required: true
  },
  color: {
    type: String,
    default: '#409eff'
  }
})
</script>

<style scoped>
.stat-card {
  background: #fff;
  border-radius: 8px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
  padding: 20px;
  border-left: 4px solid #409eff;
  transition: all 0.3s;
}

.stat-card:hover {
  box-shadow: 0 4px 16px 0 rgba(0, 0, 0, 0.15);
  transform: translateY(-2px);
}

.stat-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.stat-title {
  font-size: 14px;
  color: #909399;
}

.stat-icon {
  font-size: 24px;
}

.stat-body {
  display: flex;
  align-items: baseline;
}

.stat-value {
  font-size: 28px;
  font-weight: bold;
  color: #303133;
  margin-right: 5px;
}

.stat-unit {
  font-size: 14px;
  color: #909399;
}
</style>
