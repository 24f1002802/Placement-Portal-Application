<template>
    <div class="card shadow p-4">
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
            <h3 class = "page-title mb-0">Create Placement Drive</h3>
            <span class="badge bg-danger">
                Admin Approval Required
            </span>

        </div>

        <div v-if="company?.approval_status?.toLowerCase()==='approved'">
            <div class="row">
                <div class="col-md-6 mb-3">
                    <label class="form-label">Job Title</label>
                    <input
                        type="text"
                        class="form-control"
                        v-model="drive.job_title"
                    />
                </div>

                <div class="col-md-6 mb-3">
                    <label class="form-label">Eligibility</label>
                    <input
                        type="text"
                        class="form-control"
                        v-model="drive.eligibility"
                    />

                </div>
                <div class="col-md-12 mb-3">
                    <label class="form-label">Description</label>

                    <textarea
                        rows="4"
                        class="form-control"
                        v-model="drive.description"
                    ></textarea>

                </div>

                <div class="col-md-6 mb-3">
                    <label class="form-label">CGPA Cutoff</label>

                    <input
                        type="number"
                        step="0.1"
                        class="form-control"
                        v-model="drive.cgpa_cutoff"
                    />
                </div>

                <div class="col-md-6 mb-3">
                    <label class="form-label">Deadline</label>

                    <input
                        type="date"
                        class="form-control"
                        v-model="drive.deadline"
                    />
                </div>
            </div>

            <button
                class="
                    btn
                    btn-primary
                    px-4
                    mt-2
                "
                @click="$emit('createDrive')"
            >
                Create Drive
            </button>
        </div>

        <div v-else
            class="
                alert
                alert-warning
                text-center
                mt-3
            "
        >
            <h5 class="mb-3">Company Approval Pending</h5>
            <p class="mb-0">
                Your company account is waiting
                for admin approval.
            </p>
        </div>
    </div>
</template>


<script setup>

defineProps({
    company: {
        type: Object,
        required: true
    },

    drive: {
        type: Object,
        required: true
    }
})

defineEmits([
    "createDrive"
])

</script>

