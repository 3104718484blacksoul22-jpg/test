<template>
  <div class="prediction">
    <el-container>
      <el-header>
        <Header />
      </el-header>
      <el-container>
        <el-aside width="200px">
          <Sidebar />
        </el-aside>
        <el-main>
          <h2>能耗预测</h2>
          
          <!-- 预测表单 -->
          <el-card shadow="hover" style="margin-bottom: 20px;">
            <el-form :model="predictionForm" :rules="predictionRules" label-width="100px">
              <el-form-item label="预测日期" prop="predictionDate">
                <el-date-picker
                  v-model="predictionForm.predictionDate"
                  type="date"
                  placeholder="请选择预测日期"
                  format="YYYY-MM-DD"
                  value-format="YYYY-MM-DD"
                />
              </el-form-item>
              <el-form-item label="预测类型" prop="predictionType">
                <el-select v-model="predictionForm.predictionType" placeholder="请选择预测类型">
                  <el-option label="小时" value="hour" />
                  <el-option label="天" value="day" />
                  <el-option label="周" value="week" />
                  <el-option label="月" value="month" />
                </el-select>
              </el-form-item>
              <el-form-item>
                <el-button type="primary" @click="handlePrediction">开始预测</el-button>
                <el-button @click="handleBatchPrediction">批量预测</el-button>
              </el-form-item>
            </el-form>
          </el-card>
          
          <!-- 预测结果 -->
          <el-card shadow="hover" v-if="predictionResult">
            <template #header>
              <div class="card-header">
                <span>预测结果</span>
              </div>
            </template>
            <div class="prediction-result">
              <el-row :gutter="20">
                <el-col :span="8">
                  <div class="result-item">
                    <div class="result-label">预测日期</div>
                    <div class="result-value">{{ predictionResult.predictionDate }}</div>
                  </div>
                </el-col>
                <el-col :span="8">
                  <div class="result-item">
                    <div class="result-label">预测能耗</div>
                    <div class="result-value">{{ predictionResult.predictedValue }} kWh</div>
                  </div>
                </el-col>
                <el-col :span="8">
                  <div class="result-item">
                    <div class="result-label">置信度</div>
                    <div class="result-value">{{ (predictionResult.confidence * 100).toFixed(2) }}%</div>
                  </div>
                </el-col>
              </el-row>
              <div class="recommendation" v-if="predictionResult.recommendation">
                <h4>节能建议</h4>
                <p>{{ predictionResult.recommendation }}</p>
              </div>
            </div>
          </el-card>
          
          <!-- 批量预测结果 -->
          <el-card shadow="hover" v-if="batchPredictionResult.length > 0">
            <template #header>
              <div class="card-header">
                <span>批量预测结果</span>
              </div>
            </template>
            <el-table :data="batchPredictionResult" style="width: 100%">
              <el-table-column prop="predictionDate" label="预测日期" />
              <el-table-column prop="predictedValue" label="预测能耗(kWh)" />
              <el-table-column prop="confidence" label="置信度(%)" />
              <el-table-column prop="recommendation" label="节能建议" />
            </el-table>
          </el-card>
        </el-main>
      </el-container>
    </el-container>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { ElMessage } from 'element-plus'
import Header from '../components/layout/Header.vue'
import Sidebar from '../components/layout/Sidebar.vue'
import { createPrediction, batchPrediction } from '../api/prediction'

const predictionForm = ref({
  predictionDate: '',
  predictionType: 'day'
})

const predictionRules = ref({
  predictionDate: [
    { required: true, message: '请选择预测日期', trigger: 'blur' }
  ],
  predictionType: [
    { required: true, message: '请选择预测类型', trigger: 'blur' }
  ]
})

const predictionResult = ref(null)
const batchPredictionResult = ref([])

const handlePrediction = async () => {
  try {
    const response = await createPrediction({
      prediction_date: predictionForm.value.predictionDate,
      prediction_type: predictionForm.value.predictionType
    })
    predictionResult.value = {
      predictionDate: response.prediction_date,
      predictedValue: response.predicted_value,
      confidence: response.confidence,
      recommendation: response.recommendation
    }
    ElMessage.success('预测成功')
  } catch (error) {
    ElMessage.error('预测失败：' + (error.message || '请稍后重试'))
  }
}

const handleBatchPrediction = async () => {
  // 打开批量预测对话框
  // 这里可以实现一个对话框，让用户选择开始和结束日期
  // 然后调用批量预测API
  try {
    const response = await batchPrediction({
      start_date: '2026-04-23',
      end_date: '2026-04-30',
      prediction_type: predictionForm.value.predictionType
    })
    batchPredictionResult.value = response.predictions.map(item => ({
      predictionDate: item.prediction_date,
      predictedValue: item.predicted_value,
      confidence: (item.confidence * 100).toFixed(2),
      recommendation: item.recommendation
    }))
    ElMessage.success('批量预测成功')
  } catch (error) {
    ElMessage.error('批量预测失败：' + (error.message || '请稍后重试'))
  }
}
</script>

<style scoped>
.prediction {
  min-height: 100vh;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.prediction-result {
  padding: 20px 0;
}

.result-item {
  text-align: center;
  padding: 10px;
  border: 1px solid #ebeef5;
  border-radius: 4px;
  margin-bottom: 10px;
}

.result-label {
  font-size: 14px;
  color: #606266;
  margin-bottom: 5px;
}

.result-value {
  font-size: 20px;
  font-weight: 600;
  color: #409eff;
}

.recommendation {
  margin-top: 20px;
  padding: 15px;
  background-color: #f0f9eb;
  border-radius: 4px;
}

.recommendation h4 {
  margin-bottom: 10px;
  color: #67c23a;
}
</style>