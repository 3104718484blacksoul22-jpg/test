/**
 * 验证工具函数
 */

// 验证邮箱
export const validateEmail = (email) => {
  const reg = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/
  return reg.test(email)
}

// 验证密码强度
export const validatePassword = (password) => {
  // 至少6位
  if (password.length < 6) {
    return { valid: false, message: '密码长度至少为6位' }
  }
  
  // 可以根据需要添加更多验证规则
  return { valid: true, message: '' }
}

// 验证用户名
export const validateUsername = (username) => {
  // 3-20位字母、数字、下划线
  const reg = /^[a-zA-Z0-9_]{3,20}$/
  if (!reg.test(username)) {
    return { valid: false, message: '用户名长度在3-20位之间，只能包含字母、数字和下划线' }
  }
  return { valid: true, message: '' }
}

// 验证手机号
export const validatePhone = (phone) => {
  const reg = /^1[3-9]\d{9}$/
  return reg.test(phone)
}

// 验证数字
export const validateNumber = (value) => {
  return !isNaN(Number(value))
}

// 验证正整数
export const validatePositiveInteger = (value) => {
  const reg = /^[1-9]\d*$/
  return reg.test(value)
}

// 验证非负数
export const validateNonNegative = (value) => {
  const num = Number(value)
  return !isNaN(num) && num >= 0
}
