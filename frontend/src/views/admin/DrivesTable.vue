<template>
    <div class="dashboard-card p-4">
        <div
            class="
                d-flex
                justify-content-between
                align-items-center
                mb-4
            "
        >
            <h3  class="page-title"> Drives Details </h3>
        </div>

        <div class="mb-5">
            <h4 class="section-title mb-3"> Ongoing Drives</h4>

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
                            <th>Job Title</th>
                            <th>Eligibility</th>
                            <th>Deadline</th>
                            <th>CGPA</th>
                            <th>Status</th>
                        </tr>

                    </thead>

                    <tbody>

                        <tr v-for="drive in ongoingDrives"
                            :key="drive.id"
                        >

                        <td>{{ drive.id }}</td>
                        <td>{{ drive.job_title }}</td>
                        <td>{{ drive.eligibility }}</td>
                        <td>{{ drive.deadline }}</td>
                        <td>{{ drive.cgpa_cutoff }}</td>

                            <td>
                                <span
                                    class="badge"
                                    :class="
                                        drive.status ==='Approved'?'bg-success':
                                        drive.status ==='Rejected'?'bg-danger':
                                        'bg-warning text-dark'
                                    "
                                >
                                    {{ drive.status }}
                                </span>
                            </td>
                        </tr>

                        <tr v-if="ongoingDrives.length === 0">
                            <td
                                colspan="6"
                                class="text-center"
                            >
                                No ongoing drives found.
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>

        <div>

            <h4 class="section-title mb-3">Expired Drives</h4>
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
                            <th>Job Title</th>
                            <th>Eligibility</th>
                            <th>Deadline</th>
                            <th>CGPA</th>
                            <th>Status</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr v-for="drive in expiredDrives"
                            :key="drive.id"
                        >
                        <td>{{ drive.id }}</td>
                        <td>{{ drive.job_title }}</td>
                        <td>{{ drive.eligibility }}</td>
                        <td>{{ drive.deadline }}</td>
                        <td>{{ drive.cgpa_cutoff }}</td>

                            <td>
                                <span
                                    class="badge"
                                    :class="
                                        drive.status ==='Approved'?'bg-success':
                                        drive.status ==='Rejected'?'bg-danger':
                                        'bg-warning text-dark'
                                    "
                                >
                                    {{ drive.status }}

                                </span>
                            </td>
                        </tr>

                        <tr v-if="expiredDrives.length === 0">
                            <td
                                colspan="6"
                                class="text-center"
                            >
                                No expired drives found.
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
    drives: {
        type: Array,
        default: () => []
    }
})

const today = new Date()
today.setHours(0,0,0,0)

const ongoingDrives = computed(() => {
    return props.drives.filter(drive => {
            return new Date(drive.deadline) >= today
        }).sort((a, b) => {
            return new Date(a.deadline) - new Date(b.deadline)     
        })
})

const expiredDrives = computed(() => {
    return props.drives.filter(drive => {
            return new Date(drive.deadline) < today
        }).sort((a, b) => {
            return new Date(b.deadline) - new Date(a.deadline) 
        })
})

</script>



