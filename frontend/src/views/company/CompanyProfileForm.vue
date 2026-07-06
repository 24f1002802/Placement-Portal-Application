<template>
    <div class="card shadow p-4">
        <h3 class="page-title mb-4">Company Profile</h3>
        <div class="row">
            <div class="col-md-6 mb-3">
                <label class="form-label">Username</label>
                <input
                    type="text"
                    class="form-control"
                    v-model="profileForm.username"
                />
            </div>

            <div class="col-md-6 mb-3">
                <label class="form-label">Email</label>
                <input
                    type="email"
                    class="form-control"
                    v-model="profileForm.email"
                />
            </div>

            <div class="col-md-6 mb-3">
                <label class="form-label">Company Name</label>
                <input
                    type="text"
                    class="form-control"
                    v-model="profileForm.company_name"
                />
            </div>

            <div class="col-md-6 mb-3">
                <label class="form-label">HR Contact</label>
                <input
                    type="text"
                    class="form-control"
                    v-model="profileForm.hr_contact"
                />
            </div>

            <div class="col-md-12 mb-4">
                <label class="form-label">Website</label>
                <input
                    type="text"
                    class="form-control"
                    v-model="profileForm.website"
                />
            </div>
        </div>

        <div class="mt-2">
            <button
                class="
                    btn
                    btn-success
                    px-4
                "
                style="
                    width: auto;
                    min-width: 200px;
                "
                @click="$emit('updateProfile')"
            >
                Update Profile
            </button>
        </div>
    </div>
</template>


<script setup>

defineProps({
    profileForm: {
        type: Object,
        required: true
    }
})

defineEmits([
    "updateProfile"
])

</script>


