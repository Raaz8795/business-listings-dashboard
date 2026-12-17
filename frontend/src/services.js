import axios from 'axios'
const api = axios.create({ baseURL: import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000', timeout: 15000 })
export const getDashboard = async () => {
  const [summary, city, category, source] = await Promise.all([
    api.get('/api/dashboard/summary'),
    api.get('/api/dashboard/city-wise'),
    api.get('/api/dashboard/category-wise'),
    api.get('/api/dashboard/source-wise')
  ])
  return { summary: summary.data, city: city.data, category: category.data, source: source.data }
}
export const getListings = async (params = {}) => (await api.get('/api/listings', { params })).data
