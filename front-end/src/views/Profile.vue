<template>
  <div class="profile">
    <el-container>
      <el-header>
        <Header />
      </el-header>
      <el-container>
        <el-aside width="200px">
          <Sidebar />
        </el-aside>
        <el-main>
          <h2>个人信息</h2>
          
          <el-card shadow="hover">
            <template #header>
              <div class="card-header">
                <span>基本信息</span>
              </div>
            </template>
            <el-form :model="profileForm" :rules="profileRules" label-width="100px">
              <el-form-item label="用户名" prop="username">
                <el-input v-model="profileForm.username" placeholder="请输入用户名"></el-input>
              </el-form-item>
              <el-form-item label="邮箱" prop="email">
                <el-input v-model="profileForm.email" placeholder="请输入邮箱"></el-input>
              </el-form-item>
              <el-form-item label="密码" prop="password">
                <el-input v-model="profileForm.password" type="password" placeholder="请输入密码（留空则不修改）"></el-input>
              </el-form-item>
              <el-form-item label="确认密码" prop="confirmPassword">
                <el-input v-model="profileForm.confirmPassword" type="password" placeholder="请确认密码"></el-input>
              </el-form-item>
              <el-form-item>
                <el-button type="primary" @click="saveProfile">保存修改</el-button>
              </el-form-item>
            </el-form>
          </el-card>
          
          <el-card shadow="hover" style="margin-top: 20px;">
            <template #header>
              <div class="card-header">
                <span>账户安全</span>
              </div>
            </template>
            <div class="security-info">
              <el-row :gutter="20">
                <el-col :span="12">
                  <div class="security-item">
                    <div class="security-label">登录密码</div>
                    <div class="security-status">
                      <el-tag type="success">已设置</el-tag>
                    </div>
                    <el-button type="primary" size="small" @click="changePassword">修改</el-button>
                  </div>
                </el-col>
                <el-col :span="12">
                  <div class="security-item">
                    <div class="security-label">邮箱验证</div>
                    <div class="security-status">
                      <el-tag type="warning">未验证</el-tag>
                    </div>
                    <el-button type="primary" size="small" @click="verifyEmail">验证</el-button>
                  </div>
                </el-col>
              </el-row>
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
import { useUserStore } from '../stores/user'

const userStore = useUserStore()
const profileForm = ref({
  username: '',
  email: '',
  password: '',
  confirmPassword: ''
})

const profileRules = ref({
  username: [
    { required: true, message: '请输入用户名', trigger: 'blur' },
    { min: 3, max: 20, message: '用户名长度在3-20位之间', trigger: 'blur' }
  ],
  email: [
    { required: true, message: '请输入邮箱', trigger: 'blur' },
    { type: 'email', message: '请输入正确的邮箱格式', trigger: 'blur' }
  ],
  confirmPassword: [
    {
      validator: (rule, value, callback) => {
        if (profileForm.value.password && value !== profileForm.value.password) {
          callback(new Error('两次输入的密码不一致'))
        } else {
          callback()
        }
      },
      trigger: 'blur'
    }
  ]
})

const loadUserInfo = () => {
  // 从store获取用户信息
  const userInfo = userStore.getUserInfo
  if (userInfo) {
    profileForm.value.username = userInfo.username || ''
    profileForm.value.email = userInfo.email || ''
  }
}

const saveProfile = () => {
  // 保存个人信息
  ElMessage.success('个人信息保存成功')
}

const changePassword = () => {
  // 打开修改密码对话框
  ElMessage.info('修改密码功能开发中')
}

const verifyEmail = () => {
  // 发送邮箱验证
  ElMessage.info('邮箱验证功能开发中')
}

onMounted(() => {
  loadUserInfo()
})
</script>

<style scoped>
.profile {
  min-height: 100vh;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.security-info {
  padding: 20px 0;
}

.security-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15px;
  border-bottom: 1px solid #ebeef5;
}

.security-item:last-child {
  border-bottom: none;
}

.security-label {
  font-size: 14px;
  color: #303133;
}

.security-status {
  margin: 0 20px;
}
</style>