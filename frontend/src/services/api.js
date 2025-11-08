import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const standardizerAPI = {
  standardize: async (data) => {
    const response = await api.post('/api/v1/standardize/', data);
    return response.data;
  },

  standardizeBatch: async (descriptions) => {
    const response = await api.post('/api/v1/standardize/batch', descriptions);
    return response.data;
  },

  getCategories: async () => {
    const response = await api.get('/api/v1/standardize/categories');
    return response.data;
  },

  getMaterials: async () => {
    const response = await api.get('/api/v1/standardize/materials');
    return response.data;
  },
};

export const materialsAPI = {
  list: async (skip = 0, limit = 100) => {
    const response = await api.get(`/api/v1/materials/?skip=${skip}&limit=${limit}`);
    return response.data;
  },

  get: async (id) => {
    const response = await api.get(`/api/v1/materials/${id}`);
    return response.data;
  },

  search: async (query) => {
    const response = await api.get(`/api/v1/materials/search/?q=${query}`);
    return response.data;
  },
};

export const healthAPI = {
  check: async () => {
    const response = await api.get('/health');
    return response.data;
  },
};

export default api;
