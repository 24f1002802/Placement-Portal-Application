<template>
    <Navbar />
    <StudentSidebar/>
    <div class="main-content">
        <BlockedStudent v-if="profile.is_active === false"/>

        <div v-else>
            <StudentProfile
                v-if="
                    route.path ==='/student/dashboard'
                    ||
                    route.path ==='/student/profile'
                "

                :profile="profile"
                @updateProfile="updateProfile"
                @uploadResume="uploadResume"
            />

            <StudentDrives v-if="route.path ==='/student/drives'"

                :drives="filteredDrives"
                :applications="applications"
                :companySearch="companySearch"
                :jobSearch="jobSearch"

                @applyDrive="applyDrive"
                @updateCompanySearch="companySearch = $event"
                @updateJobSearch="jobSearch = $event"
            />

            <StudentApplications v-if="route.path ==='/student/applications'"

                :applications="activeApplications"
                @exportCSV="exportCSV"
            />

            <PlacementHistory v-if="route.path ==='/student/history'"

                :history="history"
            />
        </div>
    </div>
</template>


<script setup>

import {ref,computed,onMounted} from "vue"
import {useRoute} from "vue-router"
import { useToast } from "vue-toastification"
import api from "../../services/api"
import Navbar from "../../components/Navbar.vue"
import StudentSidebar from "./StudentSidebar.vue"
import StudentProfile from "./StudentProfile.vue"
import StudentDrives from "./StudentDrives.vue"
import StudentApplications from "./StudentApplications.vue"
import PlacementHistory from "./PlacementHistory.vue"
import BlockedStudent from "./BlockedStudent.vue"


const route = useRoute()
const toast = useToast()
const drives = ref([])
const applications = ref([])
const companySearch = ref("")
const jobSearch = ref("")
const history = ref([])
const profile = ref({})


const activeApplications = computed(() => {
return applications.value.filter(item => {
    const deadlineDate =new Date(item.deadline)
    deadlineDate.setDate(deadlineDate.getDate() + 1)
    deadlineDate.setHours(
        0,
        0,
        0,
        0
    )
    return new Date() < deadlineDate
})
})


const filteredDrives = computed(() => {
    return drives.value.filter(drive =>
        drive.company_name?.toLowerCase()
        .includes(companySearch.value.toLowerCase())
        &&
        drive.job_title?.toLowerCase()
        .includes(jobSearch.value.toLowerCase())
    )
})


const loadProfile = async () => {
    try {
        const response =await api.get("/student/profile")
        profile.value =response.data

    } catch (error) {
        console.log(error)
    }
}

const loadDrives = async () => {
    try {
        const response =await api.get("/student/approved-drives")

        drives.value =response.data

    } catch (error) {
        console.log(error)
    }
}

const loadApplications = async () => {
    try {
        const response =await api.get("/student/my-applications")

        applications.value =response.data

    } catch (error) {
        console.log(error)
    }
}


const loadHistory = async () => {
    try {
        const response =await api.get("/student/placement-history")

        history.value =response.data

    } catch (error) {
        console.log(error)
    }
}


const updateProfile = async () => {
    try {
        const response =await api.put("/student/update-profile",
            profile.value
        )

        toast.success(response.data.message)
        await loadProfile()
        await loadDrives()

    } catch (error) {
        console.log(error)
        toast.error(
            error.response?.data?.message
            ||
            "Profile update failed"
        )
    }
}


const uploadResume = async (event) => {
    try {
        const file =event.target.files[0]
        const formData =new FormData()
        formData.append("resume",file)

        const response =await api.post("/student/upload-resume",formData,
            {
                headers: {
                    "Content-Type":
                    "multipart/form-data"
                }
            }
        )
        toast.success(response.data.message)
        await loadProfile()

    } catch (error) {
        console.log(error)
        toast.error("Resume upload failed")
    }
}


const applyDrive = async (id) => {
    try {
        const response =await api.post(`/student/apply/${id}`)
        toast.success(response.data.message)
        await loadApplications()
        await loadHistory()

    } catch (error) {
        toast.error(
            error.response?.data?.message
            ||
            "Application failed"
        )
    }
}


const exportCSV = async () => {
    try {
        const response =await api.post("/student/export-applications")
        toast.success(response.data.message)
        
    } catch (error) {
        console.log(error)
        toast.error("CSV export failed")
    }
}
onMounted(async () => {
    await Promise.all([
        loadProfile(),
        loadDrives(),
        loadApplications(),
        loadHistory()

    ])
})

</script>
