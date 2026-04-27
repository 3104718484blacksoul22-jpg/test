/**
 * 格式化工具函数
 */

// 格式化日期
export const formatDate = (date, format = 'YYYY-MM-DD') => {
  if (!date) return ''
  
  const d = new Date(date)
  const year = d.getFullYear()
  const month = String(d.getMonth() + 1).padStart(2, '0')
  const day = String(d.getDate()).padStart(2, '0')
  const hours = String(d.getHours()).padStart(2, '0')
  const minutes = String(d.getMinutes()).padStart(2, '0')
  const seconds = String(d.getSeconds()).padStart(2, '0')
  
  return format
    .replace('YYYY', year)
    .replace('MM', month)
    .replace('DD', day)
    .replace('HH', hours)
    .replace('mm', minutes)
    .replace('ss', seconds)
}

// 格式化数字
export const formatNumber = (num, decimals = 2) => {
  if (num === null || num === undefined) return '0'
  return Number(num).toFixed(decimals)
}

// 格式化能耗值
export const formatEnergy = (value) => {
  if (value === null || value === undefined) return '0 kWh'
  return `${Number(value).toFixed(2)} kWh`
}

// 格式化百分比
export const formatPercentage = (value) => {
  if (value === null || value === undefined) return '0%'
  return `${Number(value * 100).toFixed(2)}%`
}

// 格式化文件大小
export const formatFileSize = (bytes) => {
  if (bytes === 0) return '0 B'
  const k = 1024
  const sizes = ['B', 'KB', 'MB', 'GB']
  const i = Math.floor(Math.log(bytes) / Math.log(k))
  return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i]
}
