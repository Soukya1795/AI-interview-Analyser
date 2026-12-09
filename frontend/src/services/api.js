import axios from 'axios';

// Base URL for our FastAPI backend
const API_BASE_URL = 'http://localhost:8000';

// Create axios instance with default settings
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: { 'Content-Type': 'application/json' },
});

// Automatically attach JWT token to every request
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Handle 401 errors globally (token expired → redirect to login)
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      localStorage.removeItem('user');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// ── Auth API ──────────────────────────────────────────────────────────────────
export const authAPI = {
  register: (data) => api.post('/auth/register', data),
  login: (data) => api.post('/auth/login', data),
  getProfile: () => api.get('/auth/profile'),
};

// ── Presentations API ─────────────────────────────────────────────────────────
export const presentationsAPI = {
  upload: (formData) =>
    api.post('/presentations/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    }),
  getAll: () => api.get('/presentations/'),
  getById: (id) => api.get(`/presentations/${id}`),
  delete: (id) => api.delete(`/presentations/${id}`),
};

// ── Analysis API ──────────────────────────────────────────────────────────────
export const analysisAPI = {
  run: (presentationId) => api.post(`/analysis/${presentationId}`),
  get: (presentationId) => api.get(`/analysis/${presentationId}`),
};

// ── Progress API ──────────────────────────────────────────────────────────────
export const progressAPI = {
  get: () => api.get('/progress/'),
};

export default api;
