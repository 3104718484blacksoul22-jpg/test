<template>
  <div class="settings">
    <el-container>
      <el-header>
        <Header />
      </el-header>
      <el-container>
        <el-aside width="200px">
          <Sidebar />
        </el-aside>
        <el-main>
          <h2>系统设置</h2>
          
          <el-tabs v-model="activeTab">
            <el-tab-pane label="系统配置" name="system">
              <el-card shadow="hover">
                <el-form :model="systemForm" label-width="120px">
                  <el-form-item label="系统名称">
                    <el-input v-model="systemForm.systemName"></el-input>
                  </el-form-item>
                  <el-form-item label="API地址">
                    <el-input v-model="systemForm.apiUrl"></el-input>
                  </el-form-item>
                  <el-form-item label="日志级别">
                    <el-select v-model="systemForm.logLevel">
                      <el-option label="DEBUG" value="debug" />
                      <el-option label="INFO" value="info" />
                      <el-option label="WARN" value="warn" />
                      <el-option label="ERROR" value="error" />
                    </el-select>
                  </el-form-item>
                  <el-form-item>
                    <el-button type="primary" @click="saveSystemSettings">保存设置</el-button>
                  </el-form-item>
                </el-form>
              </el-card>
            </el-tab-pane>
            
            <el-tab-pane label="数据库配置" name="database">
              <el-card shadow="hover">
                <el-form :model="databaseForm" label-width="120px">
                  <el-form-item label="数据库类型">
                    <el-select v-model="databaseForm.dbType">
                      <el-option label="SQLite" value="sqlite" />
                      <el-option label="MySQL" value="mysql" />
                    </el-select>
                  </el-form-item>
                  <el-form-item label="数据库地址">
                    <el-input v-model="databaseForm.dbHost"></el-input>
                  </el-form-item>
                  <el-form-item label="数据库端口">
                    <el-input v-model.number="databaseForm.dbPort"></el-input>
                  </el-form-item>
                  <el-form-item label="数据库名称">
                    <el-input v-model="databaseForm.dbName"></el-input>
                  </el-form-item>
                  <el-form-item label="用户名">
                    <el-input v-model="databaseForm.dbUser"></el-input>
                  </el-form-item>
                  <el-form-item label="密码">
                    <el-input v-model="databaseForm.dbPassword" type="password"></el-input>
                  </el-form-item>
                  <el-form-item>
                    <el-button type="primary" @click="saveDatabaseSettings">保存设置</el-button>
                  </el-form-item>
                </el-form>
              </el-card>
            </el-tab-pane>
            
            <el-tab-pane label="模型配置" name="model">
              <el-card shadow="hover">
                <el-form :model="modelForm" label-width="120px">
                  <el-form-item label="模型目录">
                    <el-input v-model="modelForm.modelDir"></el-input>
                  </el-form-item>
                  <el-form-item label="默认模型名称">
                    <el-input v-model="modelForm.defaultModel"></el-input>
                  </el-form-item>
                  <el-form-item label="模型类型">
                    <el-select v-model="modelForm.modelType">
                      <el-option label="XGBoost" value="XGBoost" />
                      <el-option label="LightGBM" value="LightGBM" />
                      <el-option label="TensorFlow" value="TensorFlow" />
                    </el-select>
                  </el-form-item>
                  <el-form-item>
                    <el-button type="primary" @click="saveModelSettings">保存设置</el-button>
                  </el-form-item>
                </el-form>
              </el-card>
            </el-tab-pane>
          </el-tabs>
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

const activeTab = ref('system')

const systemForm = ref({
  systemName: '智能家居能耗预测系统',
  apiUrl: 'http://localhost:8000',
  logLevel: 'info'
})

const databaseForm = ref({
  dbType: 'sqlite',
  dbHost: 'localhost',
  dbPort: 3306,
  dbName: 'household_energy_consumption',
  dbUser: 'root',
  dbPassword: 'root123'
})

const modelForm = ref({
  modelDir: 'models/',
  defaultModel: 'energy_prediction_model',
  modelType: 'XGBoost'
})

const saveSystemSettings = () => {
  // 保存系统设置
  ElMessage.success('系统设置保存成功')
}

const saveDatabaseSettings = () => {
  // 保存数据库设置
  ElMessage.success('数据库设置保存成功')
}

const saveModelSettings = () => {
  // 保存模型设置
  ElMessage.success('模型设置保存成功')
}
</script>

<style scoped>
.settings {
  min-height: 100vh;
}
</style>