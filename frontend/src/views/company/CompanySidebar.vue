<template>
    <div class="sidebar">
        <button
            :class="[
                'btn w-100 mb-3 sidebar-btn',
                route.path === '/company/dashboard'
                ?
                'btn-primary active-btn'
                :
                'btn-outline-secondary'
            ]"
            @click="router.push('/company/dashboard')"
        >
            Dashboard
        </button>

        <button
            :class="[
                'btn w-100 mb-3 sidebar-btn',
                route.path === '/company/profile'
                ?
                'btn-primary active-btn'
                :
                'btn-outline-secondary'
            ]"
            @click="router.push('/company/profile')"
        >
            Profile
        </button>

        <button
            :class="[
                'btn w-100 mb-3 sidebar-btn',
                route.path === '/company/create-drive'
                ?
                'btn-primary active-btn'
                :
                'btn-outline-secondary'
            ]"
            @click="router.push('/company/create-drive')"
        >
            Create Drive
        </button>

        <button
            :class="[
                'btn w-100 mb-3 sidebar-btn',
                route.path === '/company/drives'
                ?
                'btn-primary active-btn'
                :
                'btn-outline-secondary'
            ]"
            @click="router.push('/company/drives')
            "
        >
            My Drives
        </button>

        <button
            :class="[
                'btn w-100 sidebar-btn',
                route.path === '/company/applications'
                ?
                'btn-primary active-btn'
                :
                'btn-outline-secondary'
            ]"
            @click="router.push('/company/applications')"
        >
            Applications
        </button>
    </div>
</template>

<script setup>

import {useRouter,useRoute} from "vue-router"
const router = useRouter()
const route = useRoute()
</script>


