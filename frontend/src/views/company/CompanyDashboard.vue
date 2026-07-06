<template>
    <Navbar />
    <CompanySidebar/>
    <div class="main-content">
        <BlockedCompany v-if="company.is_active === false"/>

        <div v-else>
            <div v-if="route.path === '/company/dashboard'"
                class="mb-4"
            >
                <div class="card shadow-sm border-0 p-4">
                    <div
                        class="
                            d-flex
                            justify-content-between
                            align-items-center
                            flex-wrap
                            gap-2
                        "
                    >
                        <h4 class="fw-bold mb-0">Company Approval Status</h4>

                        <button class="btn btn-sm px-4 py-2"
                            style="min-width:140px;"
                            :class="
                                company.approval_status==='Approved'
                                ?
                                'btn-success'
                                :
                                'btn-warning text-dark'
                            "
                        >
                            {{ company.approval_status }}
                        </button>
                    </div>
                </div>
            </div>

            <div v-if="route.path === '/company/dashboard'"
                class="row mb-4"
            >
                <div
                    class="col-lg-4 col-md-6 mb-4"
                    v-for="drive in drives"
                    :key="drive.id"
                >
                    <div
                        class="
                        card
                        dashboard-card
                        shadow-sm
                        border-0
                        h-100
                        "
                    >
                        <div class="card-body">
                            <div
                                class="
                                    d-flex
                                    justify-content-between
                                    align-items-start
                                    mb-3
                                "
                            >
                                <h5 class="fw-bold text-primary mb-0">
                                    {{ drive.job_title }}
                                </h5>

                                <span class="badge px-3 py-2"
                                    :class="
                                        drive.status==='Approved'
                                        ?
                                        'bg-success'
                                        :
                                        drive.status==='Pending'
                                        ?
                                        'bg-warning text-dark'
                                        :
                                        'bg-danger'
                                    "
                                >
                                    {{ drive.status }}
                                </span>
                            </div>

                            <div class="mb-3">
                                <p class="text-muted mb-1">Total Applicants</p>

                                <h2 class="fw-bold text-dark">
                                    {{
                                        driveApplicants[drive.job_title]
                                        ||
                                        0
                                    }}
                                </h2>
                            </div>

                            <div>

                                <p class="text-muted mb-1">Deadline</p>

                                <span
                                    class="
                                        badge
                                        bg-light
                                        text-dark
                                        border
                                        px-3
                                        py-2
                                    "
                                >
                                    {{ drive.deadline }}
                                </span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>


            <CompanyProfileForm v-if="route.path === '/company/profile'"
                :profileForm="profileForm"
                @updateProfile="updateProfile"
            />

            <CreateDrive v-if="route.path === '/company/create-drive'"
                :company="company"
                :drive="drive"
                @createDrive="createDrive"
            />

            <CompanyDrives v-if="route.path === '/company/drives'"
                :drives="drives"
                :editingDrive="editingDrive"
                :editForm="editForm"
                :driveSearch="driveSearch"

                @startEdit="startEdit"
                @updateDrive="updateDrive"
                @deleteDrive="deleteDrive"
                @cancelEdit="editingDrive = null"
                @updateSearch="driveSearch = $event"
                @exportCSV="exportDrivesCSV"
            />

            <CompanyApplications v-if="route.path === '/company/applications'"
                :applications="applications"
                    :applicationSearch="applicationSearch"

                @updateSearch="applicationSearch = $event"
                @updateStatus="updateStatus"
                @exportCSV="exportCSV"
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
import CompanySidebar from "./CompanySidebar.vue"
import CompanyProfileForm from "./CompanyProfileForm.vue"
import CreateDrive from "./CreateDrive.vue"
import CompanyDrives from "./CompanyDrives.vue"
import CompanyApplications from "./CompanyApplications.vue"
import BlockedCompany from "./BlockedCompany.vue"

const route = useRoute()
const toast = useToast()
const company = ref({})
const drives = ref([])
const applications = ref([])
const editingDrive = ref(null)
const driveSearch = ref("")
const applicationSearch = ref("")

const profileForm = ref({
    username: "",
    email: "",
    company_name: "",
    hr_contact: "",
    website: ""
})

const drive = ref({
    job_title: "",
    description: "",
    eligibility: "",
    cgpa_cutoff: "",
    deadline: ""
})

const editForm = ref({
    job_title: "",
    description: "",
    eligibility: "",
    cgpa_cutoff: "",
    deadline: ""
})

const loadCompany = async () => {
    try {
        const response =await api.get("/company/profile")

        company.value =response.data
        profileForm.value = {
            username:response.data.username,
            email:response.data.email,
            company_name:response.data.company_name,
            hr_contact:response.data.hr_contact,
            website:response.data.website
        }

    } catch (error) {
        console.log(error)
    }
}

const loadDrives = async () => {
    try {
        const response =await api.get("/company/drives")
        drives.value =response.data

    } catch (error) {
        console.log(error)
    }
}

const loadApplications = async () => {
    try {
        const response =await api.get("/company/applications")
        applications.value =response.data

    } catch (error) {
        console.log(error)
    }
}

const createDrive = async () => {
    try {
        const response =await api.post("/company/create-drive",drive.value)

        toast.success(response.data.message)
        drive.value = {
            job_title: "",
            description: "",
            eligibility: "",
            cgpa_cutoff: "",
            deadline: ""
        }
        loadDrives()

    } catch (error) {
        toast.error(
            error.response?.data?.message
            ||
            "Drive creation failed"
        )
    }
}

const startEdit = (item) => {
    editingDrive.value = item.id
    editForm.value = {
        job_title:item.job_title,
        description:item.description,
        eligibility:item.eligibility,
        cgpa_cutoff:item.cgpa_cutoff,
        deadline:item.deadline
    }
}

const updateDrive = async () => {
    try {
        const response =await api.put(`/company/edit-drive/${editingDrive.value}`,editForm.value)

        toast.success(response.data.message)
        editingDrive.value = null
        await loadDrives()
        await loadApplications()

    } catch (error) {
        toast.error(
            error.response?.data?.message
            ||
            "Update failed")
    }
}

const deleteDrive = async (id) => {
    try {
        if (!confirm("Delete this drive?")
        ) {
            return
        }

        const response =await api.delete(`/company/delete-drive/${id}`)

        toast.success(response.data.message)
        loadDrives()

    } catch (error) {
        toast.error(
            error.response?.data?.message
            ||
            "Delete failed")
    }
}

const updateStatus =
async (id, status) => {
    try {
        const response =await api.put(`/company/update-application/${id}`,{ status })
        toast.success(response.data.message)
        await loadApplications()

    } catch (error) {
        toast.error(
            error.response?.data?.message
            ||
            "Status update failed")
    }
}

const updateProfile =
async () => {
    try {
        const response =await api.put("/company/update-profile",profileForm.value)
        toast.success(response.data.message)
        loadCompany()

    } catch (error) {
        toast.error(
            error.response?.data?.message
            ||
            "Profile update failed")
    }
}

const exportCSV = async () => {
    try {
        await api.post("/company/export-applications-csv")
        toast.success("Applications CSV export started. Check your email shortly.")

    } catch (error) {
        toast.error(
            error.response?.data?.message
            ||
            "Export failed")
    }
}

const driveApplicants = computed(() => {
    const counts = {}
    applications.value.forEach(item => {
        if (!counts[item.job_title]) {
            counts[item.job_title] = 0
        }
        counts[item.job_title] += 1
    })
    return counts
})

const exportDrivesCSV =
async () => {
    try {
        await api.post("/company/export-drives-csv")
        toast.success("Drives CSV export started. Check your email shortly.")

    } catch (error) {
        toast.error(
            error.response?.data?.message
            ||
            "Export failed")
    }
}

onMounted(async () => {
    await Promise.all([
        loadCompany(),
        loadDrives(),
        loadApplications()
    ])
})

</script>



