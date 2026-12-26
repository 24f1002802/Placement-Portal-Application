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
            <h3 class="page-title">Placement History</h3>

            <button
                class="
                    btn
                    btn-success
                    export-btn
                "
                @click="downloadCSV"
            >
                Export CSV
            </button>

        </div>

        <div class="mb-5">
            <h4 class="section-title mb-3">Applied Applications</h4>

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
                            <th>Company</th>
                            <th>Job Role</th>
                            <th>Applied Date</th>
                            <th>Deadline Date</th>
                            <th>Status</th>
                        </tr>
                    </thead>

                    <tbody>

                        <tr v-for="item in appliedHistory"                            
                            :key="item.id"
                        >

                            <td>{{ item.company_name }}</td>
                            <td>{{ item.job_title }}</td>
                            <td>{{ item.applied_at }}</td>
                            <td>{{ item.deadline }}</td>
                            <td>
                                <span class="badge bg-primary">
                                    {{ item.status }}
                                </span>
                            </td>
                        </tr>

                        <tr v-if="appliedHistory.length === 0">
                            <td colspan="5"
                                class="text-center py-4"
                            >
                                No Applied Applications
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>

        <div class="mb-5">
            <h4 class="section-title mb-3">Selected Applications</h4>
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
                            <th>Company</th>
                            <th>Job Role</th>
                            <th>Applied Date</th>
                            <th>Deadline Date</th>
                            <th>Status</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr
                            v-for="item in selectedHistory"
                            :key="item.id"
                        >
                            <td>{{ item.company_name }}</td>
                            <td>{{ item.job_title }}</td>
                            <td>{{ item.applied_at }}</td>
                            <td>{{ item.deadline }}</td>
                            <td>
                                <span class="badge bg-success">{{ item.status }}</span>
                            </td>
                        </tr>

                        <tr v-if="selectedHistory.length === 0">
                            <td colspan="5"
                                class="text-center py-4"
                            >
                                No Selected Applications
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>

        <div class="mb-5">
            <h4 class="section-title mb-3">
                Shortlisted Applications
            </h4>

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
                            <th>Company</th>
                            <th>Job Role</th>
                            <th>Applied Date</th>
                            <th>Deadline Date</th>
                            <th>Status</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr v-for="item in shortlistedHistory"
                            :key="item.id"
                        >
                            <td>{{ item.company_name }}</td>
                            <td>{{ item.job_title }}</td>
                            <td>{{ item.applied_at }}</td>
                            <td>{{ item.deadline }}</td>
                            <td>
                                <span
                                    class="
                                        badge
                                        bg-warning
                                        text-dark
                                    "
                                >
                                    {{ item.status }}
                                </span>
                            </td>
                        </tr>

                        <tr v-if="shortlistedHistory.length === 0">
                            <td colspan="5"
                                class="text-center py-4"
                            >
                                No Shortlisted Applications
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>

        <div class="mb-5">
            <h4 class="section-title mb-3">
                Scheduled Interviews
            </h4>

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
                            <th>Company</th>
                            <th>Job Role</th>
                            <th>Applied Date</th>
                            <th>Deadline Date</th>
                            <th>Status</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr
                            v-for="item in scheduledInterviews"
                            :key="item.id"
                        >

                            <td>{{ item.company_name }}</td>
                            <td>{{ item.job_title }}</td>
                            <td>{{ item.applied_at }}</td>
                            <td>{{ item.deadline }}</td>

                            <td>
                                <span
                                    class="
                                        badge
                                        bg-info
                                        text-dark
                                    "
                                >
                                    {{ item.status }}
                                </span>
                            </td>
                        </tr>

                        <tr v-if="scheduledInterviews.length === 0">
                            <td
                                colspan="7"
                                class="text-center py-4"
                            >
                                No Scheduled Interviews
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>

        <div>
            <h4 class="section-title mb-3">
                Rejected Applications
            </h4>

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
                            <th>Company</th>
                            <th>Job Role</th>
                            <th>Applied Date</th>
                            <th>Deadline Date</th>
                            <th>Status</th>
                        </tr>
                    </thead>

                    <tbody>

                        <tr v-for="item in rejectedHistory"
                            :key="item.id"
                        >
                            <td>{{ item.company_name }}</td>
                            <td>{{ item.job_title }}</td>
                            <td>{{ item.applied_at }}</td>
                            <td>{{ item.deadline }}</td>
                            <td>
                                <span class="badge bg-danger">
                                    {{ item.status }}
                                </span>
                            </td>

                        </tr>
                        <tr v-if="rejectedHistory.length === 0">
                            <td
                                colspan="5"
                                class="text-center py-4"
                            >
                                No Rejected Applications
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>
    </div>
</template>



<script setup>

import {computed} from "vue"
import { useToast } from "vue-toastification"
const toast = useToast()
const props = defineProps({
    history: {
        type: Array,
        required: true
    }
})

const isExpired = (item) => {
    const deadline = new Date(item.deadline)
    deadline.setHours(23, 59, 59, 999)
    return deadline < new Date()
}

const appliedHistory = computed(() => {
    return props.history.filter(item =>
        item.status === "Applied" &&
        isExpired(item)
    )
})

const shortlistedHistory = computed(() => {
    return props.history.filter(item =>
        item.status === "Shortlisted" &&
        isExpired(item)
    )
})

const scheduledInterviews = computed(() => {
    return props.history.filter(item =>
        item.status === "Interview Scheduled" &&
        isExpired(item)
    )
})

const selectedHistory = computed(() => {
    return props.history.filter(item =>
        item.status === "Selected" &&
        isExpired(item)
    )
})

const rejectedHistory = computed(() => {
    return props.history.filter(item =>
        item.status === "Rejected" &&
        isExpired(item)
    )
})


const downloadCSV = async () => {
    try {
        const apiOrigin = (import.meta.env.VITE_API_URL || "http://127.0.0.1:5000").replace(/\/$/, "")
        const response =
        await fetch(
            `${apiOrigin}/api/student/export-history-csv`,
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
            throw new Error(
                "Export failed"
            )
        }

        toast.success("History CSV export started. Check your email shortly.")

    } catch (error) {
        toast.error(
            "Export failed"
        )
    }
}

</script>


