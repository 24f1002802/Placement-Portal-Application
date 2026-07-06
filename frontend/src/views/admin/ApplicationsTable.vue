<template>
    <div class="dashboard-card p-4">
        <div class="d-flex justify-content-between align-items-center mb-4">

            <h3 class="page-title">Applications Details</h3>

        </div>

        <div class="mb-5">
            <h4 class="section-title mb-3"> Active Applications</h4>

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
                            <th>Student Name</th>
                            <th>Email</th>
                            <th>Company</th>
                            <th>Job Title</th>
                            <th>Resume</th>
                            <th>Status</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr v-for="application in activeApplications"
                            :key="application.id"
                            >
                            <td>{{ application.id }}</td>
                            <td>{{ application.student_name }}</td>
                            <td>{{ application.student_email }}</td>
                            <td>{{ application.company_name }}</td>
                            <td>{{ application.job_title }}</td>
                            <td>
                                <a :href="application.resume"
                                    target="_blank"
                                    class="btn btn-sm btn-primary"
                                >
                                View Resume
                                </a>
                            </td>

                            <td>
                                <span class="badge"
                                    :class="{
                                        'bg-success':application.status ==='Selected',
                                        'bg-danger':application.status ==='Rejected',
                                        'bg-warning text-dark':application.status ==='Interview Scheduled',
                                        'bg-info':application.status ==='Shortlisted',
                                        'bg-primary':application.status ==='Applied'
                                    }"
                                >
                                    {{ application.status }}
                                </span>
                            </td>

                        </tr>
                        <tr v-if="activeApplications.length === 0">
                            <td
                                colspan="7"
                                class="text-center py-4"
                            >
                                No Active Applications
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>

        <div>
            <h4 class="section-title mb-3">Expired Drive Applications</h4>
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
                            <th>Student Name</th>
                            <th>Email</th>
                            <th>Company</th>
                            <th>Job Title</th>
                            <th>Resume</th>
                            <th>Status</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr v-for=" application in expiredApplications"
                            :key="application.id"
                        >

                            <td>{{ application.id }}</td>
                            <td>{{ application.student_name }}</td>
                            <td>{{ application.student_email }}</td>
                            <td>{{ application.company_name }}</td>
                            <td>{{ application.job_title }}</td>
                            <td>
                                <a :href="application.resume"
                                    target="_blank"
                                    class="btn btn-sm btn-primary"
                                >
                                    View Resume
                                </a>
                            </td>
                            <td>
                                <span
                                    class="badge"
                                    :class="{
                                        'bg-success':application.status === 'Selected',
                                        'bg-danger':application.status === 'Rejected',
                                        'bg-warning text-dark':application.status === 'Interview Scheduled',
                                        'bg-info':application.status === 'Shortlisted',
                                        'bg-primary':application.status === 'Applied'
                                        }"
                                    >
                                    {{ application.status }}
                                </span>
                            </td>
                        </tr>

                        <tr v-if="expiredApplications.length === 0">
                            <td
                                colspan="7"
                                class="text-center py-4"
                            >
                                No Expired Drive Applications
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
const props = defineProps({
    applications: Array
})

const activeApplications = computed(() => {
    return (props.applications || []).filter(application => {
        return !application.is_expired
    })
})

const expiredApplications = computed(() => {
    return (props.applications || []).filter(application => {
        return application.is_expired
    })
})

</script>











