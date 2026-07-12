<template>
    <div class="register-page">
    <div class="container py-5">
        <div
            class="
                row
                justify-content-center
                align-items-center
            "
        >
                <div class="col-md-7">
                    <div
                        class="
                            card
                            register-card
                            shadow-lg
                            border-0
                        "
                    >
                        <div class="card-body p-5">
                            <div class="text-center mb-4">
                                <h1 class="fw-bold text-primary">
                                    Placement Portal
                                </h1>
                                <p class="text-muted">Create your account</p>
                            </div>

                            <div class="mb-4">
                                <label class="form-label">Register As</label>

                                <select class="form-select" v-model="role" required >
                                    <option value="" disabled>Select Role</option>
                                    <option value="student">Student</option>
                                    <option value="company">Company</option>
                                </select>
                            </div>

                            <form @submit.prevent="register">
                                <div class="mb-3">
                                    <label class="form-label">Username</label>

                                    <input
                                        type="text"
                                        class="form-control"
                                        v-model="username"
                                        required
                                    />

                                </div>

                                <div class="mb-3">
                                    <label class="form-label">Email</label>

                                    <input
                                        type="email"
                                        class="form-control"
                                        v-model="email"
                                        required
                                    />
                                </div>

                                <div class="mb-4">
                                    <label class="form-label">Password</label>

                                    <input
                                        type="password"
                                        class="form-control"
                                        v-model="password"
                                        required
                                    />
                                </div>


                                <div v-if="role ==='student'">
                                    <h5 class="mb-3 text-primary">
                                        Student Details
                                    </h5>

                                    <div class="mb-3">
                                        <label class="form-label">
                                            Education
                                        </label>

                                        <input
                                            type="text"
                                            class="form-control"
                                            v-model="education"
                                        />
                                    </div>

                                    <div class="mb-3">
                                        <label class="form-label">
                                            Branch
                                        </label>

                                        <input
                                            type="text"
                                            class="form-control"
                                            v-model="branch"
                                        />
                                    </div>

                                    <div class="mb-3">
                                        <label class="form-label">
                                            CGPA
                                        </label>

                                        <input
                                            type="number"
                                            step="0.1"
                                            class="form-control"
                                            v-model="cgpa"
                                        />

                                    </div>

                                    

                                    <div class="mb-4">
                                        <label class="form-label">
                                            Upload Resume
                                        </label>

                                        <input
                                            type="file"
                                            class="form-control"
                                            accept=".pdf,.doc,.docx"
                                            @change="handleResume"
                                        />
                                    </div>
                                </div>

                                <div v-if="role ==='company'">
                                    <h5 class="mb-3 text-primary">
                                        Company Details
                                    </h5>

                                    <div class="mb-3">
                                        <label class="form-label">
                                            Company Name
                                        </label>

                                        <input
                                            type="text"
                                            class="form-control"
                                            v-model="company_name"
                                        />
                                    </div>

                                    <div class="mb-3">
                                        <label class="form-label">
                                            Website
                                        </label>

                                        <input
                                            type="text"
                                            class="form-control"
                                            v-model="website"
                                        />
                                    </div>

                                    <div class="mb-4">
                                        <label class="form-label">
                                            HR Contact
                                        </label>

                                        <input
                                            type="text"
                                            class="form-control"
                                            v-model="hr_contact"
                                        />
                                    </div>
                                </div>

                                <button
                                    class="
                                        btn
                                        btn-primary
                                        w-100
                                        py-2
                                    "
                                >
                                    Register
                                </button>
                            </form>

                            <div class="text-center mt-4">
                                <span class="text-muted">
                                    Already have an account?
                                </span>
                                <br />

                                <router-link
                                    to="/"
                                    class="
                                        text-decoration-none
                                        fw-semibold
                                    "
                                >
                                    Login Here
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

import { ref } from "vue"
import { useRouter } from "vue-router"
import { useToast }
from "vue-toastification"

import api
from "../services/api"

const router = useRouter()
const toast = useToast()
const username = ref("")
const email = ref("")
const password = ref("")
const role = ref("")

const branch = ref("")
const cgpa = ref("")
const education = ref("")
const resume = ref(null)

const company_name = ref("")
const website = ref("")
const hr_contact = ref("")

const handleResume = (event) => {
    resume.value =event.target.files[0]
}

const register = async () => {

    if (
        role.value.trim() === "" ||
        role.value === "disabled"
    ) {
        toast.error("Please select a role")
        return
    }
    try {
        const formData =new FormData()

        formData.append("username",username.value)
        formData.append("email",email.value)
        formData.append("password",password.value)
        formData.append("role",role.value)

        if (role.value === "student") {
            formData.append("branch",branch.value)
            formData.append("cgpa",cgpa.value)
            formData.append("education", education.value)

            if (resume.value) {
                formData.append("resume",resume.value)
            }
        }


        if (role.value === "company") {
            formData.append("company_name",company_name.value)
            formData.append("website",website.value)
            formData.append("hr_contact",hr_contact.value)
        }


        const response =
        await api.post(
            "/register",formData,
            {
                headers: {
                    "Content-Type":
                    "multipart/form-data"
                }
            }
        )

        toast.success(response.data.message)
        setTimeout(() => {
            router.push("/")
        }, 1000)
    } catch (error) {
        toast.error(
            error.response?.data?.message
            ||
            "Registration failed"
        )
    }
}

</script>


<style scoped>

.register-page {
    min-height: 100vh;
    background:
        linear-gradient(
            135deg,
            #f8f9fa,
            #e9ecef
        );
}

.register-card {
    border-radius: 20px;
    background: white;
    overflow: hidden;
}

.form-control,
.form-select {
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