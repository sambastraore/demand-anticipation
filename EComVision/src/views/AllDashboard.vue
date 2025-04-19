<template>
  <div class="d-flex flex-column mt-4">
    <header class="mb-5">
      <h2>EComVision</h2>
      <div class="d-flex flex-wrap align-items-center gap-3">
        <select v-model="selectedInterval" @change="resetInterval" class="form-select w-auto">
          <option v-for="(value, label) in intervals" :key="label" :value="value">
            Rafraîchir toutes les {{ label }}
          </option>
        </select>

        <select v-model="sortOption" @change="applySort" class="form-select w-auto">
          <option value="">-- Aucun tri --</option>
          <option value="real_desc">Trier par baisse réelle</option>
          <option value="real_asc">Trier par hausse réelle</option>
          <option value="predicted_desc">Trier par baisse prédite</option>
          <option value="predicted_asc">Trier par hausse prédite</option>
        </select>
      </div>
    </header>

    <div class="container">
      <div class="row justify-content-center">
        <div class="col-lg-6 mb-3" v-for="(data, nom) in products" :key="nom">
          <ProductChart
            :nom="nom"
            :real="data.real"
            :predicted="data.predicted"
            :realTrend="data.real_trend"
            :predictedTrend="data.predicted_trend"
          />
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import axios from 'axios'
import ProductChart from '../components/ProductChart.vue'

const products = ref({})
const selectedInterval = ref(5000) // par défaut 5s
let intervalId = null
const sortOption = ref('predicted_asc')

const applySort = () => {
  const entries = Object.entries(products.value)

  const sorted = entries.sort(([, a], [, b]) => {
    switch (sortOption.value) {
      case 'real_desc':        // ↓ baisse réelle = tendance négative = plus petit en haut
        return a.real_trend - b.real_trend
      case 'real_asc':         // ↑ hausse réelle = tendance positive = plus grand en haut
        return b.real_trend - a.real_trend
      case 'predicted_desc':   // ↓ baisse prédite = tendance négative
        return a.predicted_trend - b.predicted_trend
      case 'predicted_asc':    // ↑ hausse prédite = tendance positive
        return b.predicted_trend - a.predicted_trend
      default:
        return 0
    }
  })

  // ⚠️ Important : recrée un objet simple sans transformer les types
  const sortedObject = {}
  for (const [key, value] of sorted) {
    sortedObject[key] = value
  }

  products.value = sortedObject
}
const intervals = {
  '5s': 5000,
  '1min': 60 * 1000,
  '5min': 5 * 60 * 1000,
  '1h': 60 * 60 * 1000,
  '5h': 5 * 60 * 60 * 1000,
  '12h': 12 * 60 * 60 * 1000,
  '24h': 24 * 60 * 60 * 1000,
}

// Get data from the API
const fetchData = async () => {
  try {
    const res = await axios.get("http://localhost:5000/api/metrics")
    products.value = res.data
    applySort()
  } catch (error) {
    console.error('Erreur lors du chargement des données :', error)
  }
}

const resetInterval = () => {
  clearInterval(intervalId)
  intervalId = setInterval(fetchData, selectedInterval.value)
}

onMounted(async () => {
  await fetchData()
  intervalId = setInterval(fetchData, selectedInterval.value)
})

onUnmounted(() => {
  clearInterval(intervalId)
})
</script>
