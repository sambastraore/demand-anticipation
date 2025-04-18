<template>
  <div class="card bg-dark text-white p-3 shadow-sm">
    <h5 class="mb-3">{{ nom }}</h5>
    <p>Réel : 📉 {{ trendLabel(realTrend) }} | Prédiction : 🧠 {{ trendLabel(predictedTrend) }}</p>
    <canvas ref="chartRef" height="200"></canvas>
  </div>
</template>

<script setup>
import { onMounted, ref, nextTick, watch } from 'vue'
import { Chart, registerables } from 'chart.js'

Chart.register(...registerables)

const props = defineProps({
  nom: String,
  real: Object, // { date: [], value: [] }
  predicted: Object, // { date: [], value: [] }
  realTrend: Number,
  predictedTrend: Number,
})

const chartRef = ref(null)
let chartInstance = null

const trendLabel = (trend) => {
  if (trend > 0) return 'hausse'
  if (trend < 0) return 'diminution'
  return 'stable'
}

const createChart = () => {
  if (!chartRef.value) return

  const labels = [...props.real.date, ...props.predicted.date]
  const realValues = [...props.real.value]
  const predictedValues = [...props.predicted.value]

  if (chartInstance) {
    chartInstance.destroy()
  }

  chartInstance = new Chart(chartRef.value, {
    type: 'line',
    data: {
      labels,
      datasets: [
        {
          label: 'Réel',
          data: [...realValues, ...Array(predictedValues.length).fill(null)],
          borderColor: 'rgb(59,130,246)',
          backgroundColor: 'rgba(59,130,246, 0.1)',
          tension: 0.4,
        },
        {
          label: 'Prédiction',
          data: [...Array(realValues.length).fill(null), ...predictedValues],
          borderColor: 'orange',
          borderDash: [5, 5],
          tension: 0.4,
        },
      ],
    },
    options: {
      responsive: true,
      plugins: {
        legend: { position: 'top' },
        tooltip: { mode: 'index', intersect: false },
      },
      scales: {
        x: {
          title: { display: true, text: 'Date' },
        },
        y: {
          title: { display: true, text: 'Valeur' },
        },
      },
    },
  })
}

onMounted(() => {
  nextTick(() => {
    createChart()
  })
})

watch(
  () => [props.real, props.predicted],
  () => {
    createChart()
  },
)
</script>

<style scoped>
.card {
  border-radius: 1rem;
  width: 100%;
}
</style>
