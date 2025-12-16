// src/services/api.js
// import axios from "axios";

// const API = axios.create({
//   baseURL: "http://127.0.0.1:8000",
//   headers: {
//     "Content-Type": "application/json",
//   },
// });

// export const loginUser = (data) =>
//   API.post("/api/token/", data);

// export default API;


import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:8000",
});

// 🔐 Attach token automatically
API.interceptors.request.use((req) => {
  const token = localStorage.getItem("access");
  if (token) {
    req.headers.Authorization = `Bearer ${token}`;
  }
  return req;
});

export const login = (username, password) =>
  API.post("/api/token/", { username, password });

export default API;
