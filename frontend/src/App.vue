<script setup>
import { ref, onMounted } from 'vue'

const dashboardData = ref([])
const isLoading = ref(true)

const fetchDashboardData = async () => {
  try {
    // Fetching from your FastAPI backend
    const response = await fetch('http://127.0.0.1:8081/api/data')
    const result = await response.json()
    
    dashboardData.value = result.data
  } catch (error) {
    console.error("Failed to fetch data:", error)
  } finally {
    isLoading.value = false 
  }
}

onMounted(() => {
  fetchDashboardData()
})
</script>

<template>
  <div class="dashboard-container">
    <header>
      <h1>Portfolio Analytics Dashboard</h1>
    </header>

    <main>
      <div v-if="isLoading" class="loading-spinner">
        Loading data from Python...
      </div>
      
      <div v-else class="data-table">
        <h2>Monthly Overview</h2>
        <table>
          <thead>
            <tr>
              <th>Month</th>
              <th>Sales</th>
              <th>Visitors</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="row in dashboardData" :key="row.month">
              <td>{{ row.month }}</td>
              <td>{{ row.sales }}</td>
              <td>{{ row.visitors }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </main>
  </div>
</template>

<style scoped>
.dashboard-container {
  padding: 20px;
  font-family: sans-serif;
  max-width: 800px;
  margin: 0 auto;
}
table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 15px;
}
th, td {
  border: 1px solid #ddd;
  padding: 12px 8px;
  text-align: left;
}
th {
  background-color: #f4f4f4;
}
.loading-spinner {
  font-size: 1.2rem;
  color: #666;
  margin-top: 20px;
}
</style>