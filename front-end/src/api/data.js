import request from './request'

// 获取能耗数据
export const getPowerConsumption = (params) => {
  return request({
    url: '/api/v1/data/consumption',
    method: 'get',
    params
  })
}

// 创建能耗数据
export const createPowerConsumption = (data) => {
  return request({
    url: '/api/v1/data/consumption',
    method: 'post',
    data
  })
}

// 获取数据统计信息
export const getStatistics = (params) => {
  return request({
    url: '/api/v1/data/statistics',
    method: 'get',
    params
  })
}
