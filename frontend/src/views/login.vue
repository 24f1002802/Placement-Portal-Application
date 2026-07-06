<template>
    <div class="login-page">
        <div class="container">
            <div class="row justify-content-center align-items-center min-vh-100">
                <div class="col-md-5">
                    <div class="card login-card shadow-lg border-0">
                        <div class="card-body p-5">
                            <div class="text-center mb-4">
                                <h1 class="fw-bold text-primary" >
                                    Placement Portal
                                </h1>
                                <p class="text-muted">
                                    Login to continue
                                </p>
                            </div>

                            <form @submit.prevent="login">
                                <div class="mb-4">
                                    <label class="form-label">
                                        Email
                                    </label>
                                    <input
                                        type="email"
                                        class="form-control"
                                        v-model="email"
                                        placeholder="Enter your email"
                                        required
                                    />
                                </div>

                                <div class="mb-4">
                                    <label class="form-label">
                                        Password
                                    </label>

                                    <input
                                        type="password"
                                        class="form-control"
                                        v-model="password"
                                        placeholder="Enter your password"
                                        required
                                    />
                                </div>

                                <button
                                    class="
                                        btn
                                        btn-primary
                                        w-100
                                        py-2
                                    "
                                    
                                >
                                    Login
                                </button>

                            </form>

                            <div class="mt-4 text-center">
                                <span class="text-muted">
                                    Don't have an account?
                                </span>
                                <br />
                                <router-link
                                    to="/register"
                                    class="
                                        text-decoration-none
                                        fw-semibold
                                    "
                                >
                                    Create Account
                                </router-link>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

</template>


<script setup>

import { ref }from "vue"
import { useRouter }from "vue-router"
import api from "../services/api"
import { useToast } from "vue-toastification"

const router = useRouter()
const email = ref("")
const password = ref("")
const toast = useToast()
const login = async () => {
    try {
        const response =
        await api.post(
            "/login",
            {
                email:email.value,
                password:password.value
            }
        )

        localStorage.setItem(
            "token",
            response.data.access_token
        )

        localStorage.setItem(
            "role",
            response.data.role
        )

        toast.success("Login successful")
        const role =response.data.role

        if (role === "admin") {
        router.push("/admin/dashboard")
        } else if (
        role === "student"
        ) {
        router.push("/student/dashboard")
        } else {
        router.push("/company/dashboard")
        }

    } catch (error) {
        toast.error(
            error.response?.data?.message
            ||
            "Login failed"
        )
    }
}

</script>


<style scoped>
.login-page {
    min-height: 100vh;
    background:
        linear-gradient(
            135deg,
            #f8f9fa,
            #e9ecef
        );
}

.login-card {
    border-radius: 20px;
    overflow: hidden;
    background: white;
}

.form-control {
    border-radius: 10px;
    padding: 12px;
}


.btn {
    border-radius: 10px;
    font-weight: 600;
    font-size: 16px;
}

.form-label {
    font-weight: 500;
}

</style>