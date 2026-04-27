<template>
  <div class="energy-chart" ref="chartRef"></div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import * as echarts from 'echarts'

const chartRef = ref(null)
let chart = null

const initChart = () => {
  if (chartRef.value) {
    chart = echarts.init(chartRef.value)
    updateChart()
  }
}

const updateChart = () => {
  if (!chart) return
  
  const option = {
    tooltip: {
      trigger: 'axis'
    },
    legend: {
      data: ['实际能耗', '预测能耗']
    },
    grid: {
      left: '3%',
      right: '4%',
      bottom: '3%',
      containLabel: true
    },
    xAxis: {
      type: 'category',
      boundaryGap: false,
      data: ['1日', '2日', '3日', '4日', '5日', '6日', '7日', '8日', '9日', '10日']
    },
    yAxis: {
      type: 'value',
      name: '能耗值 (kWh)'
    },
    series: [
      {
        name: '实际能耗',
        type: 'line',
        data: [3.2, 4.5, 3.8, 5.2, 4.8, 3.9, 4.2, null, null, null],
        smooth: true,
        lineStyle: {
          color: '#409eff'
        }
      },
      {
        name: '预测能耗',
        type: 'line',
        data: [null, null, null, null, null, null, 4.2, 4.5, 4.0, 3.8],
        smooth: true,
        lineStyle: {
          color: '#e6a23c',
          type: 'dashed'
        }
      }
    ]
  }
  
  chart.setOption(option)
}

const handleResize = () => {
  chart?.resize()
}

onMounted(() => {
  initChart()
  window.addEventListener('resize', handleResize)
})

onUnmounted(() => {
  window.removeEventListener('resize', handleResize)
  chart?.dispose()
})
</script>

<style scoped>
.energy-chart {
  width: 100%;
  height: 400px;
}
</style>