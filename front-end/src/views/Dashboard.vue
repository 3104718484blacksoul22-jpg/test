<template>
  <div class="dashboard">
    <el-container>
      <el-header>
        <Header />
      </el-header>
      <el-container>
        <el-aside width="200px">
          <Sidebar />
        </el-aside>
        <el-main>
          <h2>仪表盘</h2>
          
          <!-- 统计卡片 -->
          <el-row :gutter="20">
            <el-col :span="6">
              <StatCard title="总能耗" value="125.6" unit="kWh" :icon="DataLine" color="#409eff" />
            </el-col>
            <el-col :span="6">
              <StatCard title="今日能耗" value="4.2" unit="kWh" :icon="Sunny" color="#67c23a" />
            </el-col>
            <el-col :span="6">
              <StatCard title="平均能耗" value="3.8" unit="kWh/天" :icon="DataAnalysis" color="#e6a23c" />
            </el-col>
            <el-col :span="6">
              <StatCard title="节能建议" value="5" unit="条" :icon="Lightning" color="#f56c6c" />
            </el-col>
          </el-row>
          
          <!-- 图表区域 -->
          <el-row :gutter="20" style="margin-top: 20px;">
            <el-col :span="12">
              <el-card shadow="hover">
                <template #header>
                  <div class="card-header">
                    <span>能耗趋势</span>
                  </div>
                </template>
                <LineChart />
              </el-card>
            </el-col>
            <el-col :span="12">
              <el-card shadow="hover">
                <template #header>
                  <div class="card-header">
                    <span>能耗分布</span>
                  </div>
                </template>
                <PieChart />
              </el-card>
            </el-col>
          </el-row>
          
          <el-row :gutter="20" style="margin-top: 20px;">
            <el-col :span="24">
              <el-card shadow="hover">
                <template #header>
                  <div class="card-header">
                    <span>能耗预测</span>
                  </div>
                </template>
                <PredictionChart />
              </el-card>
            </el-col>
          </el-row>
        </el-main>
      </el-container>
    </el-container>
  </div>
</template>

<script setup>
import Header from '../components/layout/Header.vue'
import Sidebar from '../components/layout/Sidebar.vue'
import StatCard from '../components/StatCard.vue'
import LineChart from '../components/Charts/LineChart.vue'
import PieChart from '../components/Charts/PieChart.vue'
import PredictionChart from '../components/Charts/PredictionChart.vue'
import { DataLine, Sunny, DataAnalysis, Lightning } from '@element-plus/icons-vue'
</script>

<style scoped>
.dashboard {
  min-height: 100vh;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
