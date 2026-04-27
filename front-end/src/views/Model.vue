<template>
  <div class="model">
    <el-container>
      <el-header>
        <Header />
      </el-header>
      <el-container>
        <el-aside width="200px">
          <Sidebar />
        </el-aside>
        <el-main>
          <h2>模型管理</h2>
          
          <!-- 模型列表 -->
          <el-card shadow="hover" style="margin-bottom: 20px;">
            <template #header>
              <div class="card-header">
                <span>模型列表</span>
                <el-button type="primary" @click="handleAddModel">添加模型</el-button>
              </div>
            </template>
            <el-table :data="modelList" style="width: 100%">
              <el-table-column prop="id" label="模型ID" width="80" />
              <el-table-column prop="modelName" label="模型名称" />
              <el-table-column prop="modelType" label="模型类型" />
              <el-table-column prop="isActive" label="是否活跃" width="100">
                <template #default="scope">
                  <el-switch v-model="scope.row.isActive" @change="handleToggleActive(scope.row)" />
                </template>
              </el-table-column>
              <el-table-column prop="createdAt" label="创建时间" width="180" />
              <el-table-column label="操作" width="150">
                <template #default="scope">
                  <el-button type="primary" size="small" @click="handleEditModel(scope.row)">编辑</el-button>
                  <el-button type="danger" size="small" @click="handleDeleteModel(scope.row.id)">删除</el-button>
                </template>
              </el-table-column>
            </el-table>
          </el-card>
          
          <!-- 模型训练 -->
          <el-card shadow="hover">
            <template #header>
              <div class="card-header">
                <span>模型训练</span>
              </div>
            </template>
            <el-form :model="trainForm" :rules="trainRules" label-width="100px">
              <el-form-item label="模型名称" prop="modelName">
                <el-input v-model="trainForm.modelName" placeholder="请输入模型名称"></el-input>
              </el-form-item>
              <el-form-item label="模型类型" prop="modelType">
                <el-select v-model="trainForm.modelType" placeholder="请选择模型类型">
                  <el-option label="XGBoost" value="XGBoost" />
                  <el-option label="LightGBM" value="LightGBM" />
                  <el-option label="TensorFlow" value="TensorFlow" />
                </el-select>
              </el-form-item>
              <el-form-item label="训练数据" prop="trainingDataPath">
                <el-input v-model="trainForm.trainingDataPath" placeholder="请输入训练数据路径"></el-input>
              </el-form-item>
              <el-form-item label="模型参数" prop="params">
                <el-input type="textarea" v-model="trainForm.params" placeholder="请输入模型参数（JSON格式）"></el-input>
              </el-form-item>
              <el-form-item>
                <el-button type="primary" @click="handleTrainModel">开始训练</el-button>
              </el-form-item>
            </el-form>
          </el-card>
        </el-main>
      </el-container>
    </el-container>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import Header from '../components/layout/Header.vue'
import Sidebar from '../components/layout/Sidebar.vue'
import { getModelConfigs, createModelConfig, updateModelConfig, deleteModelConfig, trainModel } from '../api/model'

const modelList = ref([])
const trainForm = ref({
  modelName: '',
  modelType: 'XGBoost',
  trainingDataPath: '',
  params: '{"n_estimators": 100, "max_depth": 6, "learning_rate": 0.1}'
})

const trainRules = ref({
  modelName: [
    { required: true, message: '请输入模型名称', trigger: 'blur' }
  ],
  modelType: [
    { required: true, message: '请选择模型类型', trigger: 'blur' }
  ],
  trainingDataPath: [
    { required: true, message: '请输入训练数据路径', trigger: 'blur' }
  ]
})

const fetchModelConfigs = async () => {
  try {
    const response = await getModelConfigs()
    modelList.value = response.map(item => ({
      id: item.id,
      modelName: item.model_name,
      modelType: item.model_type,
      isActive: item.is_active === 1,
      createdAt: item.created_at
    }))
  } catch (error) {
    console.error('获取模型配置失败:', error)
  }
}

const handleAddModel = () => {
  // 打开添加模型对话框
  ElMessage.info('添加模型功能开发中')
}

const handleEditModel = (model) => {
  // 打开编辑模型对话框
  ElMessage.info('编辑模型功能开发中')
}

const handleDeleteModel = async (modelId) => {
  try {
    await ElMessageBox.confirm('确定要删除这个模型吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    await deleteModelConfig(modelId)
    ElMessage.success('模型删除成功')
    fetchModelConfigs()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('模型删除失败')
    }
  }
}

const handleToggleActive = async (model) => {
  try {
    await updateModelConfig(model.id, {
      is_active: model.isActive ? 1 : 0
    })
    ElMessage.success('模型状态更新成功')
  } catch (error) {
    model.isActive = !model.isActive // 恢复原来的状态
    ElMessage.error('模型状态更新失败')
  }
}

const handleTrainModel = async () => {
  try {
    const response = await trainModel({
      model_name: trainForm.value.modelName,
      model_type: trainForm.value.modelType,
      params: JSON.parse(trainForm.value.params),
      training_data_path: trainForm.value.trainingDataPath
    })
    if (response.status === 'success') {
      ElMessage.success('模型训练成功')
      fetchModelConfigs()
    } else {
      ElMessage.error('模型训练失败：' + response.message)
    }
  } catch (error) {
    ElMessage.error('模型训练失败：' + (error.message || '请稍后重试'))
  }
}

onMounted(() => {
  fetchModelConfigs()
})
</script>

<style scoped>
.model {
  min-height: 100vh;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>