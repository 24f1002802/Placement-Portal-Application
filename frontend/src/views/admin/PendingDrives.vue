<template>
    <div class="card shadow p-4">
        <div
            class="
                d-flex
                justify-content-between
                align-items-center
                mb-4
            "
        >
            <h3  class="page-title">Pending Drive Approvals</h3>
            <span class="badge bg-danger">
                {{ pendingDrives.length }}
            </span>

        </div>
        <div v-if="pendingDrives.length === 0"
            class="text-center py-5"
        >
            <h5 class="text-muted">No Pending Drives</h5>
        </div>

        <div v-else class="row">
            <div class="col-md-6 mb-4"
                v-for="drive in pendingDrives"
                :key="drive.id"
            >
                <div class="card shadow h-100 rounded-4">
                    <div class="card-body">
                        <h4 class="fw-bold text-info mb-3 text-break">
                            {{ drive.job_title }}
                        </h4>

                        <p class="mb-2 text-break">
                            <strong>Company:</strong>
                            {{ drive.company_name }}
                        </p>

                        <p class="mb-2 text-break">
                            <strong>Eligibility:</strong>
                            {{ drive.eligibility }}
                        </p>

                        <p class="mb-2 text-break">
                            <strong>Minimum CGPA:</strong>
                            {{ drive.cgpa_cutoff }}
                        </p>

                        <p class="mb-2 text-break">
                            <strong>Deadline:</strong>
                            {{ drive.deadline }}
                        </p>

                        <p class="mb-3 text-break">
                            <strong>Status:</strong>
                            <span class=" badge bg-warning text-dark">
                                {{ drive.status }}
                            </span>
                        </p>

                        <div class="d-flex gap-2 mt-4">
                            <button class="btn btn-success w-100"
                                @click="$emit('approveDrive',drive.id)" 
                            >
                                Approve
                            </button>

                            <button class="btn btn-danger w-100"
                                @click="$emit('rejectDrive',drive.id)"
                            >
                                Reject
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
</template>


<script setup>

defineProps({
    pendingDrives: {
        type: Array,
        default: () => []
    }
})


defineEmits([
    "approveDrive",
    "rejectDrive"
])

</script>










