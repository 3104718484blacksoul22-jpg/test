import request from './request'

// 创建预测
export const createPrediction = (data) => {
  return request({
    url: '/api/v1/prediction',
    method: 'post',
    data
  })
}

// 批量预测
export const batchPrediction = (data) => {
  return request({
    url: '/api/v1/prediction/batch',
    method: 'post',
    data
  })
}

// 获取预测历史
export const getPredictionHistory = (params) => {
  return request({
    url: '/api/v1/prediction/history',
    method: 'get',
    params
  })
}
