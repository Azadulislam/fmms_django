// src/axios.js
import axios from "axios";
import store from "../store";

// Create an Axios instance
const axiosInstance = axios.create({
  baseURL: "http://127.0.0.1:8000/api/v1/", // change as needed
  headers: {
    "Content-Type": "application/json",
  },
});

// Add Request Interceptor
axiosInstance.interceptors.request.use(
  config => {
    const accessToken = store.state.token;
    if (accessToken) {
      config.headers.Authorization = `Bearer ${accessToken}`;
    }
    return config;
  },
  error => Promise.reject(error)
);

// Optional: Response interceptor (for token refresh)
axiosInstance.interceptors.response.use(
  response => response,
  async error => {
    const originalRequest = error.config;
    console.log(localStorage.getItem('isAuthenticated') === 'true');
    if (error.response?.status === 401 && !originalRequest._retry && localStorage.getItem('isAuthenticated') === 'true') {
      console.log('calling refresh');
      originalRequest._retry = true;
      try {
        const refresh = localStorage.getItem("refresh");
        const res = await axios.post("http://127.0.0.1:8000/api/v1/auth/jwt/refresh/", {
          refresh: refresh,
        });
        const newAccess = res.data.access;
        localStorage.setItem("access", newAccess);
        axiosInstance.defaults.headers.Authorization = `Bearer ${newAccess}`;
        originalRequest.headers.Authorization = `Bearer ${newAccess}`;
        return axiosInstance(originalRequest);
      } catch (err) {
        localStorage.removeItem("access");
        localStorage.removeItem("refresh");
        localStorage.removeItem("isAuthenticated");
        // window.location.href = "/login";
      }
    }

    return Promise.reject(error);
  }
);

export default axiosInstance;
