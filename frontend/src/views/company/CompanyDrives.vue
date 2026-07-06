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

            <h3 class="page-title">My Placement Drives</h3>
            <div class="d-flex gap-2 align-items-center">

                <button class="btn btn-success export-btn"
                    @click="$emit('exportCSV')"
                >
                    <i class="bi bi-envelope-paper me-2"></i>
                    Export CSV To Email
                </button>

                <input
                    type="text"
                    class="form-control search-box"
                    placeholder="Search Drive"
                    :value="driveSearch"
                    @input="
                        $emit('updateSearch',$event.target.value)"
                />
            </div>
        </div>

        <div class="mb-5">
            <h4 class="section-title mb-3">Active Drives</h4>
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
                            <th>Job Title</th>
                            <th>Eligibility</th>
                            <th>CGPA</th>
                            <th>Deadline</th>
                            <th>Status</th>
                            <th>Actions</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr v-for="drive in activeDrives"
                            :key="drive.id"
                        >
                            <template v-if="editingDrive !==drive.id">
                                <td>{{ drive.id }}</td>
                                <td>{{ drive.job_title }}</td>
                                <td>{{ drive.eligibility }}</td>
                                <td>{{ drive.cgpa_cutoff }}</td>
                                <td>{{ drive.deadline }}</td>
                                <td>
                                    <span class="badge"
                                        :class="
                                            drive.status
                                            ?.toLowerCase()
                                            ===
                                            'approved'
                                            ?
                                            'bg-success'
                                            :
                                            drive.status
                                            ?.toLowerCase()
                                            ===
                                            'rejected'
                                            ?
                                            'bg-danger'
                                            :
                                            'bg-warning text-dark'
                                        "
                                    >
                                        {{ drive.status }}
                                    </span>
                                </td>

                                <td>
                                    <div class="d-flex gap-2">
                                        <button
                                            class="btn btn-primary btn-sm"
                                            @click="$emit('startEdit',drive)"
                                        >
                                            <i class="bi bi-pencil"></i>
                                            Edit
                                        </button>

                                        <button
                                            class="
                                                btn
                                                btn-danger
                                                btn-sm
                                            "
                                            @click="$emit('deleteDrive',drive.id)"
                                        >
                                            Delete
                                        </button>
                                    </div>
                                </td>
                            </template>

                            <template v-else>
                                <td>{{ drive.id }}</td>
                                <td>
                                    <input
                                        type="text"
                                        class="form-control"
                                        v-model="editForm.job_title"
                                    />
                                </td>
                                <td>
                                    <input
                                        type="text"
                                        class="form-control"

                                        v-model="editForm.eligibility"
                                    />
                                </td>
                                <td>
                                    <input
                                        type="number"
                                        step="0.1"
                                        class="form-control"

                                        v-model="editForm.cgpa_cutoff"
                                    />
                                </td>
                                <td>
                                    <input
                                        type="date"
                                        class="form-control"
                                        v-model="editForm.deadline"
                                    />
                                </td>
                                <td>

                                    <span
                                        class="
                                            badge
                                            bg-info
                                            text-dark
                                        "
                                    >
                                        Editing
                                    </span>
                                </td>
                                <td>
                                    <div class="d-flex gap-2">
                                        <button
                                            class="
                                                btn
                                                btn-success
                                                btn-sm
                                            "
                                            @click="$emit('updateDrive')"
                                        >
                                            Save
                                        </button>

                                        <button
                                            class="
                                                btn
                                                btn-secondary
                                                btn-sm
                                            "
                                            @click="$emit('cancelEdit')"
                                        >
                                            Cancel
                                        </button>
                                    </div>
                                </td>
                            </template>
                        </tr>

                        <tr v-if="activeDrives.length === 0">
                            <td
                                colspan="7"
                                class="text-center py-4"
                            >
                                No Active Drives Found
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>

        <div>
            <h4 class="section-title mb-3">
                Expired Drives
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
                            <th>Job Title</th>
                            <th>Eligibility</th>
                            <th>CGPA</th>
                            <th>Deadline</th>
                            <th>Status</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr
                            v-for="drive in expiredDrives"
                            :key="drive.id"
                        >
                            <td>{{ drive.id }}</td>
                            <td>{{ drive.job_title }}</td>
                            <td>{{ drive.eligibility }}</td>
                            <td>{{ drive.cgpa_cutoff }}</td>
                            <td>{{ drive.deadline }}</td>
                            <td>
                                <span
                                    class="badge"
                                    :class="
                                        drive.status
                                        ?.toLowerCase()
                                        ===
                                        'approved'
                                        ?
                                        'bg-success'
                                        :
                                        drive.status
                                        ?.toLowerCase()
                                        ===
                                        'rejected'
                                        ?
                                        'bg-danger'
                                        :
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
                                class="text-center py-4"
                            >
                                No Expired Drives Found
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
        required: true
    },
    editingDrive: {
        type: Number,
        default: null
    },
    editForm: {
        type: Object,
        required: true
    },
    driveSearch: {
        type: String,
        required: true
    }
})


defineEmits([
    "startEdit",
    "updateDrive",
    "deleteDrive",
    "cancelEdit",
    "exportCSV",
    "updateSearch"
])

const activeDrives = computed(() => {
    const search =props.driveSearch.toLowerCase().trim()

    return props.drives.filter(drive => {
        if (!drive.deadline) {
            return false
        }
        const deadlineDate =new Date(drive.deadline)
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
            drive.job_title
                ?.toLowerCase()
                .includes(search)
            ||
            drive.eligibility
                ?.toLowerCase()
                .includes(search)
            ||
            drive.status
                ?.toLowerCase()
                .includes(search)
        )
    })
})


const expiredDrives = computed(() => {
    return props.drives.filter(drive => {
        if (!drive.deadline) {
            return false
        }
        const deadlineDate =new Date(drive.deadline)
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


