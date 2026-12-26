<template>
    <div class="card shadow p-4">
        <h3 class="page-title mb-4">
            My Profile
        </h3>

        <div class="row">
            <div class="col-md-6 mb-3">
                <label class="form-label">Username</label>

                <input
                    type="text"
                    class="form-control"
                    v-model="profile.username"
                />
            </div>

            <div class="col-md-6 mb-3">
                <label class="form-label">Email</label>

                <input
                    type="email"
                    class="form-control"
                    v-model="profile.email"
                />
            </div>

            <div class="col-md-6 mb-3">
                <label class="form-label">Branch</label>

                <input
                    type="text"
                    class="form-control"
                    v-model="profile.branch"
                />

            </div>

            <div class="col-md-6 mb-3">
                <label class="form-label">CGPA</label>

                <input
                    type="number"
                    step="0.1"
                    class="form-control"
                    v-model="profile.cgpa"
                />
            </div>

            <div class="col-md-6 mb-3">
                <label class="form-label">Education</label>

                <input
                    type="text"
                    class="form-control"
                    v-model="profile.education"
                />
            </div>

            <div class="col-md-6 mb-3">
                <label class="form-label">Upload Resume</label>

                <input
                    type="file"
                    class="form-control"
                    accept=".pdf,.doc,.docx"
                    @change="onResumeChange"
                />
            </div>
        </div>

        <div class="d-flex gap-2 flex-wrap mt-3">
            <button class="btn btn-success"

                @click="update"
            >
                Update Profile
            </button>

            <a
                v-if="profile.resume"
                :href="`${API_ORIGIN}/uploads/${profile.resume}`"
                target="_blank"
                class="btn btn-primary"
            >
                View Resume
            </a>
        </div>
    </div>
</template>


<script setup>

import { ref } from "vue"
import { API_ORIGIN } from "../../services/api"

const selectedResume = ref(null)

const onResumeChange = (event) => {
    selectedResume.value = event.target.files[0]
}

const update = () => {
    emit("updateProfile", selectedResume.value)
}

defineProps({
    profile: {
        type: Object,
        required: true
    }
})

const emit = defineEmits([
"updateProfile"
])

</script>

