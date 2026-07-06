<template>
    <div>
        <div class="card shadow p-4 mb-4">
            <div class="row">
                <div class="col-md-6 mb-3">
                    <input
                        type="text"
                        class="form-control search-box"
                        placeholder="Search Company"
                        :value="companySearch"

                        @input="$emit('updateCompanySearch',$event.target.value)"
                    />
                </div>

                <div class="col-md-6 mb-3">
                    <input
                        type="text"
                        class="form-control search-box"
                        placeholder="Search Job"
                        :value="jobSearch"

                        @input="$emit('updateJobSearch',$event.target.value)"
                    />
                </div>
            </div>
        </div>

        <div class="card shadow p-4">
            <h3 class="page-title mb-4">
                Approved Placement Drives
            </h3>


            <div class="row">
                <div class="col-md-4 mb-4"
                    v-for="drive in drives"
                    :key="drive.id"
                >
                    <div
                        class="
                            card
                            shadow
                            h-100
                            dashboard-card
                        "
                    >
                        <div class="card-body">
                            <h4 class="mb-3 text-break">
                                {{ drive.job_title }}
                            </h4>

                            <p class=" text-break">
                                <strong>Company:</strong>
                                {{ drive.company_name }}

                            </p>

                            <p class=" text-break">
                                {{ drive.description }}
                            </p>

                            <p class=" text-break">
                                <strong>Eligibility:</strong>
                                {{ drive.eligibility }}
                            </p>

                            <p class=" text-break">
                                <strong>Minimum CGPA:</strong>
                                {{ drive.cgpa_cutoff }}
                            </p>

                            <p class=" text-break">
                                <strong>Deadline:</strong>
                                {{ drive.deadline }}
                            </p>

                            <button
                                class="btn w-100 mt-2"
                                :class="
                                    isApplied(drive.id)
                                    ?
                                    'btn-success'
                                    :
                                    !drive.is_eligible
                                    ?
                                    'btn-secondary'
                                    :
                                    'btn-primary'
                                "
                                :disabled="
                                    isApplied(drive.id)
                                    ||
                                    !drive.is_eligible
                                "
                                @click="$emit('applyDrive',drive.id)"
                            >
                                {{
                                    isApplied(drive.id)
                                    ?
                                    'Applied'
                                    :
                                    !drive.is_eligible
                                    ?
                                    'Not Eligible'
                                    :
                                    'Apply'
                                }}
                            </button>
                        </div>
                    </div>
                </div>

                <div
                    v-if="drives.length === 0"
                    class="text-center py-5"
                >
                    <h5>No Placement Drives Found</h5>
                </div>
            </div>
        </div>
    </div>
</template>


<script setup>

const props = defineProps({
    drives: {
        type: Array,
        required: true
    },
    applications: {
        type: Array,
        required: true
    },

    companySearch: {
        type: String,
        required: true
    },

    jobSearch: {
        type: String,
        required: true
    }
})


defineEmits([
    "applyDrive",
    "updateCompanySearch",
    "updateJobSearch"
])

const isApplied = (driveId) => {
    return props.applications.some(application =>
        application.drive_id === driveId
    )
}

</script>

