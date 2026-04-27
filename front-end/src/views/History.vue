<template>
  <div class="history">
    <el-container>
      <el-header>
        <Header />
      </el-header>
      <el-container>
        <el-aside width="200px">
          <Sidebar />
        </el-aside>
        <el-main>
          <h2>历史能耗数据</h2>
          
          <!-- 筛选条件 -->
          <el-card shadow="hover" style="margin-bottom: 20px;">
            <el-form :inline="true" :model="searchForm" class="search-form">
              <el-form-item label="时间范围">
                <el-date-picker
                  v-model="searchForm.dateRange"
                  type="daterange"
                  range-separator="至"
                  start-placeholder="开始日期"
                  end-placeholder="结束日期"
                  format="YYYY-MM-DD"
                  value-format="YYYY-MM-DD"
                />
              </el-form-item>
              <el-form-item label="设备类型">
                <el-select v-model="searchForm.deviceType" placeholder="请选择设备类型">
                  <el-option label="全部" value="" />
                  <el-option label="空调" value="air conditioner" />
                  <el-option label="冰箱" value="refrigerator" />
                  <el-option label="洗衣机" value="washing machine" />
                  <el-option label="热水器" value="water heater" />
                  <el-option label="照明" value="lighting" />
                </el-select>
              </el-form-item>
              <el-form-item label="房间">
                <el-select v-model="searchForm.room" placeholder="请选择房间">
                  <el-option label="全部" value="" />
                  <el-option label="客厅" value="living room" />
                  <el-option label="卧室" value="bedroom" />
                  <el-option label="厨房" value="kitchen" />
                  <el-option label="卫生间" value="bathroom" />
                </el-select>
              </el-form-item>
              <el-form-item>
                <el-button type="primary" @click="handleSearch">查询</el-button>
                <el-button @click="resetForm">重置</el-button>
              </el-form-item>
            </el-form>
          </el-card>
          
          <!-- 数据表格 -->
          <el-card shadow="hover">
            <el-table :data="dataList" style="width: 100%">
              <el-table-column prop="timestamp" label="时间" width="180" />
              <el-table-column prop="powerValue" label="能耗值(kWh)" />
              <el-table-column prop="voltage" label="电压(V)" />
              <el-table-column prop="current" label="电流(A)" />
              <el-table-column prop="powerFactor" label="功率因数" />
              <el-table-column prop="deviceType" label="设备类型" />
              <el-table-column prop="room" label="房间" />
            </el-table>
            
            <!-- 分页 -->
            <el-pagination
              @size-change="handleSizeChange"
              @current-change="handleCurrentChange"
              :current-page="currentPage"
              :page-sizes="[10, 20, 50, 100]"
              :page-size="pageSize"
              layout="total, sizes, prev, pager, next, jumper"
              :total="total"
              style="margin-top: 20px;"
            />
          </el-card>
        </el-main>
      </el-container>
    </el-container>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import Header from '../components/layout/Header.vue'
import Sidebar from '../components/layout/Sidebar.vue'
import { getPowerConsumption } from '../api/data'

const searchForm = ref({
  dateRange: [],
  deviceType: '',
  room: ''
})

const dataList = ref([])
const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(0)

const handleSearch = async () => {
  // 调用API获取数据
  try {
    const response = await getPowerConsumption({
      start_time: searchForm.value.dateRange[0],
      end_time: searchForm.value.dateRange[1],
      device_type: searchForm.value.deviceType,
      room: searchForm.value.room,
      limit: pageSize.value
    })
    dataList.value = response.map(item => ({
      timestamp: item.timestamp,
      powerValue: item.power_value,
      voltage: item.voltage,
      current: item.current,
      powerFactor: item.power_factor,
      deviceType: item.device_type,
      room: item.room
    }))
    total.value = response.length
  } catch (error) {
    console.error('获取数据失败:', error)
  }
}

const resetForm = () => {
  searchForm.value = {
    dateRange: [],
    deviceType: '',
    room: ''
  }
}

const handleSizeChange = (size) => {
  pageSize.value = size
  handleSearch()
}

const handleCurrentChange = (current) => {
  currentPage.value = current
  handleSearch()
}

onMounted(() => {
  handleSearch()
})
</script>

<style scoped>
.history {
  min-height: 100vh;
}

.search-form {
  margin-bottom: 0;
}
</style>