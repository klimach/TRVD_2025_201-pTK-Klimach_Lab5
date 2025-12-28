import axios from 'axios'

// Create axios instance
const api = axios.create({
  baseURL: 'http://localhost:8000/api',
  headers: {
    'Content-Type': 'application/json'
  }
})

// Request interceptor - add auth token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// Response interceptor - handle errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Unauthorized - clear token and redirect to login
      localStorage.removeItem('access_token')
      if (window.location.pathname !== '/login') {
        window.location.href = '/login'
      }
    }
    return Promise.reject(error)
  }
)

// Auth API
export const authAPI = {
  async register(data) {
    const response = await api.post('/auth/register', data)
    return response.data
  },

  async login(credentials) {
    const response = await api.post('/auth/login', credentials)
    return response.data
  }
}

// Posts API
export const postsAPI = {
  async getAll() {
    const response = await api.get('/posts/')
    return response.data
  },

  async getById(id) {
    const response = await api.get(`/posts/${id}`)
    return response.data
  },

  async create(data) {
    const response = await api.post('/posts/', data)
    return response.data
  },

  async createWithImage(formData) {
    const response = await api.post('/posts/with-image', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })
    return response.data
  },

  async delete(id) {
    await api.delete(`/posts/${id}`)
  },

  async toggleLike(id) {
    const response = await api.post(`/posts/${id}/like`)
    return response.data
  }
}

// Comments API
export const commentsAPI = {
  async getByPostId(postId) {
    const response = await api.get(`/comments/post/${postId}`)
    return response.data
  },

  async create(postId, data) {
    const response = await api.post(`/comments/post/${postId}`, data)
    return response.data
  },

  async toggleLike(id) {
    const response = await api.post(`/comments/${id}/like`)
    return response.data
  },

  async delete(id) {
    await api.delete(`/comments/${id}`)
  }
}

// Users API
export const usersAPI = {
  async getMe() {
    const response = await api.get('/users/me')
    return response.data
  },

  async getByUsername(username) {
    const response = await api.get(`/users/username/${username}`)
    return response.data
  },

  async getUserPosts(userId) {
    const response = await api.get(`/users/${userId}/posts`)
    return response.data
  },

  async updateMe(data) {
    const response = await api.put('/users/me', data)
    return response.data
  },

  async follow(userId) {
    const response = await api.post(`/users/${userId}/follow`)
    return response.data
  },

  async unfollow(userId) {
    const response = await api.delete(`/users/${userId}/follow`)
    return response.data
  },

  async isFollowing(userId) {
    const response = await api.get(`/users/${userId}/is-following`)
    return response.data
  }
}

export default api
