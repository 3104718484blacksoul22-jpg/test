import axios from 'axios'
import { useUserStore } from '../stores/user'
import { ElMessage } from 'element-plus'

// 创建axios实例
const request = axios.create({
  baseURL: '/api',
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json'
  }
})

// 请求拦截器
request.interceptors.request.use(
  config => {
    const userStore = useUserStore()
    const token = userStore.token
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  error => {
    return Promise.reject(error)
  }
)

// 响应拦截器
request.interceptors.response.use(
  response => {
    console.log('请求成功:', response)
    return response.data
  },
  error => {
    console.error('请求错误详情:', error)
    if (error.response) {
      console.error('错误响应:', error.response)
      switch (error.response.status) {
        case 401:
          ElMessage.error('用户名或密码错误')
          break
        case 403:
          ElMessage.error('没有权限访问')
          break
        case 404:
          ElMessage.error('请求的资源不存在: ' + error.config.url)
          break
        case 500:
          ElMessage.error('服务器内部错误')
          break
        default:
          const msg = error.response.data?.message || '请求失败'
          ElMessage.error(msg)
      }
    } else if (error.request) {
      console.error('没有收到响应:', error.request)
      ElMessage.error('服务器未响应，请检查后端是否启动')
    } else {
      console.error('请求配置错误:', error.message)
      ElMessage.error('请求配置错误: ' + error.message)
    }
    return Promise.reject(error)
  }
)

export default request