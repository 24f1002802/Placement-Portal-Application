<template>
    <div class="dashboard-card p-4">
        <div
            class="
                d-flex
                justify-content-between
                align-items-center
                flex-wrap
                gap-3
                mb-4
            "
        >
            <h3 class="page-title">
                My Active Applications
            </h3>

            <button class="btn btn-success export-btn"
                @click="downloadCSV"
            >
                Export CSV
            </button>

        </div>

        <div class="table-responsive">
            <table
                class="
                    table
                    table-bordered
                    table-hover
                    align-middle
                "
            >
                <thead class="table-primary">
                    <tr>
                        <th>ID</th>
                        <th>Company</th>
                        <th>Job Role</th>
                        <th>Apply Date</th>
                        <th>Deadline</th>
                        <th>Status</th>
                    </tr>
                </thead>

                <tbody>
                    <tr v-for="item in activeApplications"
                        :key="item.application_id"
                    >
                        <td>{{ item.application_id }}</td>
                        <td>{{ item.company_name }}</td>
                        <td>{{ item.job_title }}</td>
                        <td>{{new Date(item.applied_at).toLocaleDateString()}}</td>
                        <td>{{ item.deadline }}</td>
                        <td>
                            <span class="badge"
                                :class="
                                    item.status ==='Selected'
                                    ?
                                    'bg-success'
                                    :
                                    item.status ==='Rejected'
                                    ?
                                    'bg-danger'
                                    :
                                    item.status ==='Shortlisted'
                                    ?
                                    'bg-warning text-dark'
                                    :
                                    item.status ==='Interview Scheduled'
                                    ?
                                    'bg-info text-dark'
                                    :
                                    'bg-primary'
                                "
                            >
                                {{ item.status }}
                            </span>
                        </td>
                    </tr>

                    <tr v-if="activeApplications.length === 0">
                        <td
                            colspan="6"
                            class="text-center py-4"
                        >
                            No Active Applications Found
                        </td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>
</template>


<script setup>

import {computed} from "vue"
import { useToast } from "vue-toastification"

const toast = useToast()
const props = defineProps({
    applications: {
        type: Array,
        required: true
    }
})

const currentDate = new Date()
const activeApplications = computed(() => {
    return (props.applications || []).filter(item => {
        const deadlineDate =new Date(item.deadline)
        deadlineDate.setDate(deadlineDate.getDate() + 1)
        deadlineDate.setHours(
            0,
            0,
            0,
            0
        )
        return new Date() < deadlineDate
    })
})


const downloadCSV = async () => {
    try {
        const apiOrigin = (import.meta.env.VITE_API_URL || "http://127.0.0.1:5000").replace(/\/$/, "")
        const response = await fetch(`${apiOrigin}/api/student/export-applications`,
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                    Authorization:
                        `Bearer ${localStorage.getItem("token")}`
                }
            }
        )

        if (!response.ok) {
            throw new Error("Export failed")
        }
        toast.success("CSV export started. Check your email shortly.")
        
    } catch (error) {
        toast.error("Export failed")
    }
}

</script>


