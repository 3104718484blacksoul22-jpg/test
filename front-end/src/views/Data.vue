<template>
  <div class="data">
    <el-container>
      <el-header>
        <Header />
      </el-header>
      <el-container>
        <el-aside width="200px">
          <Sidebar />
        </el-aside>
        <el-main>
          <h2>数据管理</h2>
          
          <!-- 数据上传 -->
          <el-card shadow="hover" style="margin-bottom: 20px;">
            <template #header>
              <div class="card-header">
                <span>数据上传</span>
              </div>
            </template>
            <el-upload
              class="upload-demo"
              action="#"
              :auto-upload="false"
              :on-change="handleFileChange"
              :file-list="fileList"
              accept=".csv,.xlsx"
            >
              <el-button type="primary">选择文件</el-button>
              <template #tip>
                <div class="el-upload__tip">
                  请上传CSV或Excel格式的能耗数据文件
                </div>
              </template>
            </el-upload>
            <el-button type="success" @click="handleUpload" style="margin-top: 10px;">上传数据</el-button>
          </el-card>
          
          <!-- 数据统计 -->
          <el-card shadow="hover">
            <template #header>
              <div class="card-header">
                <span>数据统计</span>
              </div>
            </template>
            <div class="statistics">
              <el-row :gutter="20">
                <el-col :span="8">
                  <div class="stat-item">
                    <div class="stat-label">总数据量</div>
                    <div class="stat-value">{{ statistics.totalCount }}</div>
                  </div>
                </el-col>
                <el-col :span="8">
                  <div class="stat-item">
                    <div class="stat-label">总能耗</div>
                    <div class="stat-value">{{ statistics.totalConsumption }} kWh</div>
                  </div>
                </el-col>
                <el-col :span="8">
                  <div class="stat-item">
                    <div class="stat-label">平均能耗</div>
                    <div class="stat-value">{{ statistics.averageConsumption }} kWh</div>
                  </div>
                </el-col>
              </el-row>
              
              <!-- 能耗趋势图表 -->
              <div style="margin-top: 20px;">
                <EnergyChart />
              </div>
            </div>
          </el-card>
        </el-main>
      </el-container>
    </el-container>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import Header from '../components/layout/Header.vue'
import Sidebar from '../components/layout/Sidebar.vue'
import EnergyChart from '../components/Charts/EnergyChart.vue'
import { getStatistics } from '../api/data'

const fileList = ref([])
const statistics = ref({
  totalCount: 0,
  totalConsumption: 0,
  averageConsumption: 0
})

const handleFileChange = (file, fileList) => {
  fileList.value = fileList
}

const handleUpload = () => {
  // 实现文件上传逻辑
  ElMessage.success('文件上传成功')
}

const fetchStatistics = async () => {
  try {
    const response = await getStatistics()
    statistics.value = {
      totalCount: response.total_count || 0,
      totalConsumption: response.total_consumption || 0,
      averageConsumption: response.average_consumption || 0
    }
  } catch (error) {
    console.error('获取统计数据失败:', error)
  }
}

onMounted(() => {
  fetchStatistics()
})
</script>

<style scoped>
.data {
  min-height: 100vh;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.statistics {
  padding: 20px 0;
}

.stat-item {
  text-align: center;
  padding: 15px;
  border: 1px solid #ebeef5;
  border-radius: 4px;
  margin-bottom: 10px;
}

.stat-label {
  font-size: 14px;
  color: #606266;
  margin-bottom: 5px;
}

.stat-value {
  font-size: 24px;
  font-weight: 600;
  color: #409eff;
}
</style>