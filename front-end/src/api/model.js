import request from './request'

// 获取模型配置列表
export const getModelConfigs = () => {
  return request({
    url: '/api/v1/model/config',
    method: 'get'
  })
}

// 创建模型配置
export const createModelConfig = (data) => {
  return request({
    url: '/api/v1/model/config',
    method: 'post',
    data
  })
}

// 更新模型配置
export const updateModelConfig = (id, data) => {
  return request({
    url: `/api/v1/model/config/${id}`,
    method: 'put',
    data
  })
}

// 删除模型配置
export const deleteModelConfig = (id) => {
  return request({
    url: `/api/v1/model/config/${id}`,
    method: 'delete'
  })
}

// 训练模型
export const trainModel = (data) => {
  return request({
    url: '/api/v1/model/train',
    method: 'post',
    data
  })
}
