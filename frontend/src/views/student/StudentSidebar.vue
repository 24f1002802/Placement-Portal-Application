<template>
    <div class="sidebar">
        <button
            :class="[
                'btn w-100 mb-3 sidebar-btn',
                route.path === '/student/dashboard'
                ?
                'btn-primary active-btn'
                :
                'btn-outline-secondary'
            ]"
            @click="router.push('/student/dashboard')"
        >
            <i
                class="
                    bi
                    bi-speedometer2
                    me-2
                "
            ></i>
            Dashboard
        </button>

        <button
            :class="[
                'btn w-100 mb-3 sidebar-btn',
                route.path === '/student/drives'
                ?
                'btn-primary active-btn'
                :
                'btn-outline-secondary'
            ]"
            @click="router.push('/student/drives')"
        >
            <i
                class="
                    bi
                    bi-briefcase
                    me-2
                "
            ></i>
            Placement Drives
        </button>

        <button
            :class="[
                'btn w-100 mb-3 sidebar-btn',
                route.path === '/student/applications'
                ?
                'btn-primary active-btn'
                :
                'btn-outline-secondary'
            ]"

            @click="router.push('/student/applications')"
        >

            <i
                class="
                    bi
                    bi-file-earmark-text
                    me-2
                "
            ></i>
            Applications
        </button>

        <button
            :class="[
                'btn w-100 sidebar-btn',
                route.path === '/student/history'
                ?
                'btn-primary active-btn'
                :
                'btn-outline-secondary'
            ]"
            @click="router.push('/student/history')"
        >
            <i
                class="
                    bi
                    bi-clock-history
                    me-2
                "
            ></i>
            Placement History
        </button>
    </div>
</template>


<script setup>

import {useRouter,useRoute} from "vue-router"
const router = useRouter()
const route = useRoute()
</script>


