<template>

    <div class="bg-white text-dark p-3 sidebar">
        <button
            :class="['btn w-100 mb-3 sidebar-btn',
                route.path ==='/admin/dashboard'
                ?
                'btn-primary active-btn'
                :
                'btn-outline-secondary'
            ]"
            @click="router.push('/admin/dashboard')"
        >
            Dashboard
        </button>

        <button
            :class="[
                'btn w-100 mb-3 sidebar-btn',
                route.path ==='/admin/pending-companies'
                ?
                'btn-primary active-btn'
                :
                'btn-outline-secondary'
            ]"

            @click="router.push('/admin/pending-companies')"
        >
            Pending Companies

            <span class=" badge bg-danger ms-2">
                {{ pendingCompanies.length }}
            </span>
        </button>

        <button
            :class="[
                'btn w-100 mb-3 sidebar-btn',
                route.path ==='/admin/pending-drives'
                ?
                'btn-primary active-btn'
                :
                'btn-outline-secondary'
            ]"
            @click=" router.push( '/admin/pending-drives')"
        >
            Pending Drives

            <span class=" badge bg-danger ms-2 ">
                {{ pendingDrives.length }}
            </span>
        </button>

        <button
            :class="[
                'btn w-100 mb-3 sidebar-btn',
                route.path ==='/admin/students'
                ?
                'btn-primary active-btn'
                :
                'btn-outline-secondary'
            ]"

            @click="router.push('/admin/students')"
        >
            Students
        </button>

        <button
            :class="[
                'btn w-100 mb-3 sidebar-btn',
                route.path ==='/admin/companies'
                ?
                'btn-primary active-btn'
                :
                'btn-outline-secondary'
            ]"

            @click="router.push('/admin/companies')"
        >
            Companies
        </button>

        <button
            :class="[
                'btn w-100 mb-3 sidebar-btn',
                route.path ==='/admin/drives'
                ?
                'btn-primary active-btn'
                :
                'btn-outline-secondary'
            ]"

            @click="router.push('/admin/drives')"
        >
            Drives
        </button>

        <button
            :class="[
                'btn w-100 sidebar-btn',
                route.path ==='/admin/applications'
                ?
                'btn-primary active-btn'
                :
                'btn-outline-secondary'
            ]"

            @click="router.push('/admin/applications')"
        >
            Applications
        </button>
    </div>
</template>


<script setup>

import {useRouter,useRoute} from "vue-router"
const router = useRouter()
const route = useRoute()
defineProps({
    pendingCompanies: Array,
    pendingDrives: Array
})

</script>













