<template>

    <div class="dashboard-card p-4">

        <!-- HEADER -->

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
            <h3 class="page-title">Student Applications</h3>

            <div
                class="
                    d-flex
                    gap-2
                    align-items-center
                    flex-wrap
                "
            >

            <button class="btn btn-success"
                @click="$emit('exportCSV')"
            >

                <i
                    class="
                        bi
                        bi-envelope-paper
                        me-2
                    "
                ></i>
                Export CSV To Email

            </button>
                <input
                    type="text"
                    class="form-control search-box"
                    placeholder="Search Application"

                    :value="applicationSearch"
                    @input="$emit('updateSearch',$event.target.value)"                    
                />
            </div>

        </div>

        <div class="mb-5">
            <h4 class="section-title mb-3">
                Active Drive Applications
            </h4>

            <div class="table-responsive">
                <table
                    class="
                        table
                        table-bordered
                        table-hover
                    "
                >

                    <thead class="table-primary">
                        <tr>
                            <th>ID</th>
                            <th>Student</th>
                            <th>Email</th>
                            <th>Drive</th>
                            <th>Deadline</th>
                            <th>Status</th>
                            <th>Resume</th>
                            <th>Update Status</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr v-for="application in activeApplications"   
                            :key="application.id"
                        >
                            <td>{{ application.id }}</td>
                            <td>{{ application.student_name }}</td>
                            <td>{{ application.student_email }}</td>
                            <td>{{ application.job_title }}</td>
                            <td>{{ application.deadline }}</td>
                            <td>
                                <span class="badge"
                                    :class="
                                        application.status ==='Selected'                                        
                                        ?
                                        'bg-success'
                                        :
                                        application.status ==='Rejected'
                                        ?
                                        'bg-danger'
                                        :
                                        application.status ==='Shortlisted'
                                        ?
                                        'bg-warning text-dark'
                                        :
                                        application.status ==='Interview Scheduled'
                                        ?
                                        'bg-info text-dark'
                                        :
                                        'bg-primary'
                                    "
                                >
                                    {{ application.status }}
                                </span>
                            </td>

                            <td>
                                <a v-if="application.resume"
                                    :href="`${API_ORIGIN}/uploads/${application.resume}`"
                                    target="_blank"
                                    class="btn btn-success btn-sm"
                                >
                                    View Resume
                                </a>

                                <span v-else class="badge bg-danger">
                                    No Resume
                                </span>
                            </td>

                            <td>
                                <select class="form-select"
                                    :value="application.status"
                                    @change="
                                        $emit(
                                            'updateStatus',
                                            application.id,
                                            $event.target.value
                                        )
                                    "
                                >
                                    <option>Applied</option>
                                    <option>Shortlisted</option>
                                    <option>Interview Scheduled</option>
                                    <option>Selected</option>
                                    <option>Rejected</option>
                                </select>
                            </td>
                        </tr>

                        <tr v-if="activeApplications.length === 0">
                            <td
                                colspan="8"
                                class="text-centre py-4"
                            >
                                No Active Applications Found
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>

        <div>
            <h4 class="section-title mb-3">Deadline Passed Applications</h4>
            <div class="table-responsive">
                <table
                    class="
                        table
                        table-bordered
                        table-hover
                    "
                >
                    <thead class="table-primary">
                        <tr>
                            <th>ID</th>
                            <th>Student</th>
                            <th>Email</th>
                            <th>Drive</th>
                            <th>Deadline</th>
                            <th>Status</th>
                            <th>Resume</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr v-for="application in expiredApplications" 
                            :key="application.id"
                        >
                            <td>{{ application.id }}</td>
                            <td>{{ application.student_name }}</td>
                            <td>{{ application.student_email }}</td>
                            <td>{{ application.job_title }}</td>
                            <td>{{ application.deadline }}</td>
                            <td>
                                <span class="badge"
                                    :class="
                                        application.status ==='Selected'
                                        ?
                                        'bg-success'
                                        :
                                        application.status ==='Rejected'
                                        ?
                                        'bg-danger'
                                        :
                                        application.status ==='Shortlisted'
                                        ?
                                        'bg-warning text-dark'
                                        :
                                        application.status ==='Interview Scheduled'
                                        ?
                                        'bg-info text-dark'
                                        :
                                        'bg-primary'
                                    "
                                >
                                    {{ application.status }}
                                </span>
                            </td>

                            <td>
                                <a v-if="application.resume"
                                    :href="`${API_ORIGIN}/uploads/${application.resume}`"
                                    target="_blank"
                                    class="btn btn-success btn-sm"
                                >
                                    View Resume
                                </a>

                                <span v-else class="badge bg-danger">
                                    No Resume
                                </span>
                            </td>
                        </tr>

                        <tr v-if="expiredApplications.length === 0">
                            <td
                                colspan="7"
                                class="text-center py-4"
                            >
                                No Expired Applications Found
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
import { API_ORIGIN } from "../../services/api"
const props = defineProps({
    applications: {
        type: Array,
        required: true
    },
    applicationSearch: {
        type: String,
        required: true
    }
})


defineEmits([
    "updateStatus",
    "exportCSV",
    "updateSearch"
])


const activeApplications = computed(() => {
    const search =
    props.applicationSearch.toLowerCase().trim()

    return props.applications.filter(application => {
        if (!application.deadline) {return false}

        const deadlineDate =new Date(application.deadline)
    
        deadlineDate.setHours(
            23,
            59,
            59,
            999
        )

        const isActive =deadlineDate >= new Date()
        
        if (!isActive) {
            return false
        }

        if (!search) {
            return true
        }

        return (
            application.student_name
                ?.toLowerCase()
                .includes(search)

            ||
            application.student_email
                ?.toLowerCase()
                .includes(search)
            ||
            application.job_title
                ?.toLowerCase()
                .includes(search)
            ||
            application.status
                ?.toLowerCase()
                .includes(search)
        )
    })
})


const expiredApplications = computed(() => {
    return props.applications.filter(application => {
        if (!application.deadline) {
            return false
        }
        const deadlineDate =
        new Date(application.deadline)
        deadlineDate.setHours(
            23,
            59,
            59,
            999
        )
        return deadlineDate < new Date()
    })
})

</script>


