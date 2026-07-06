<template>
    <div
        class="
        d-flex
        justify-content-center
        justify-content-md-start
        "
    >
        <h4 class="section-title mb-0">Company Approval Status</h4>

        <button
            class="
                btn
                btn-sm
                px-3
                py-2
            "

            :class="
                company.approval_status==='Approved'
                ?
                'btn-success'
                :
                company.approval_status==='Pending'
                ?
                'btn-warning text-dark'
                :
                'btn-danger'
            "
        >
            {{ company.approval_status }}
        </button>
    </div>
</template>

<script setup>

defineProps({
    company: {
        type: Object,
        required: true
    }
})

</script>

