import axios from "axios"

export const API_ORIGIN = (
    import.meta.env.VITE_API_URL || "http://127.0.0.1:5000"
).replace(/\/$/, "")

const api = axios.create({
    baseURL: `${API_ORIGIN}/api`
})

api.interceptors.request.use(
    (config) => {
        const token =localStorage.getItem("token")

        if (token) {
            config.headers.Authorization =
            `Bearer ${token}`
        }
        return config
    }
)

export default api
