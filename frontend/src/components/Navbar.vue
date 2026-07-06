<template>
    <nav
        class="
            navbar
            navbar-expand-lg
            navbar-dark
            bg-primary
            shadow-sm
            fixed-top
            px-3
        "
    >

        <div
            class="
                container-fluid
                d-flex
                justify-content-between
                align-items-center-
                flex-wrap
            "
        >

            <div class="d-flex align-items-center gap-2 flex-wrap">
                <span
                    class="navbar-brand fw-bold mb-0"
                >
                    Placement Portal
                </span>

                <span class="dashboard-title text-light">
                    {{ dashboardTitle }}
                </span>

            </div>

            <div
                class="
                    d-flex
                    align-items-center
                    gap-2
                    mt-2
                    mt-lg-0
                "
            >

                <span class="text-light">
                    {{ username }}
                </span> 

                <button class="btn btn-danger" @click="logout">
                    Logout
                </button>

            </div>
        </div>
    </nav>

</template>


<script setup>

import {ref, onMounted} from "vue"
import {useRouter} from "vue-router"
import api from "../services/api"

const router = useRouter()
const username = ref("")
const dashboardTitle = ref("")

const loadNavbar = async () => {
    try {const role = localStorage.getItem("role")
        
        if (role === "admin") {
            dashboardTitle.value = "Admin Dashboard"
            username.value = "Administrator"
        }

        else if (role === "company") {
            dashboardTitle.value = "Company Dashboard"

            const response = await api.get("/company/profile")
            username.value = response.data.company_name
        }

        else if (role === "student") {
            dashboardTitle.value = "Student Dashboard"

            const response = await api.get( "/student/profile")
            username.value = response.data.username
        }

    } catch (error) {console.log(error)}
        
}

const logout = () => {
    localStorage.removeItem("token")
    localStorage.removeItem("role")
    router.push("/")
}

onMounted(() => {loadNavbar()})

</script>


<style scoped>

.navbar {
    min-height: 78px;
    z-index: 1200;
}

.dashboard-title {
    font-size: 16px;
    font-weight: 600;
    white-space: nowrap;
}

@media (max-width: 768px) {

    .navbar {
        min-height: 95px;
    }

    .dashboard-title {
        font-size: 14px;
    }
}

</style>