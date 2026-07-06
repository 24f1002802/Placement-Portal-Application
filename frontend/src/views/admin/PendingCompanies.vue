<template>
    <div class="card shadow main-card p-4">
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
            <h3  class="page-title">Pending Company Approvals</h3>
            <span
                class="
                    badge
                    bg-danger
                    total-badge
                "
            >
                {{ pendingCompanies.length }}
            </span>
        </div>

        <div v-if="pendingCompanies.length === 0"
            class="text-center py-5"
        >
            <h5 class="text-muted">No Pending Companies</h5>
        </div>
         
        <div v-else class="row">
            <div
                class="
                    col-xl-6
                    col-lg-6
                    col-md-12
                    mb-4
                "
                v-for="company in pendingCompanies"
                :key="company.id"
            >

                <div class="card shadow-sm h-100">
                    <div class="card-body">
                        <h4
                            class="
                                fw-bold
                                text-warning
                                mb-3
                                text-break
                            "
                        >
                            {{ company.company_name }}

                        </h4>

                        <p class="mb-3 text-break">
                            <strong>Website:</strong>
                            {{ company.website }}

                        </p>


                        <p class="mb-3 text-break">
                            <strong>Email:</strong>
                            {{ company.email }}

                        </p>

                        <p class="mb-3 text-break">
                            <strong>Contact:</strong>
                            {{ company.hr_contact }}

                        </p>

                        <p class="mb-3 text-break">
                            <strong>Status:</strong>
                            <span
                                class="badge bg-danger"
                                style="font-size: 14px;"
                            >
                                {{company.approval_status}}
                            </span>
                        </p>

                        <div class="d-flex flex-column flex-md-row gap-2 mt-3">
                            <button class="btn btn-success w-100"
                                @click="$emit('approveCompany',company.id)"
                            >
                                Approve
                            </button>


                            <button class="btn btn-danger w-100"
                                @click="$emit('rejectCompany',company.id)"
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
    pendingCompanies: Array
})

defineEmits([
    "approveCompany",
    "rejectCompany"
])

</script>








