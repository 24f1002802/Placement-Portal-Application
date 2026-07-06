<template>
    <Navbar />
    <AdminSidebar
        :pendingCompanies="pendingCompanies"
        :pendingDrives="pendingDrives"
    />

    <div class="main-content">
        <DashboardOverview v-if="route.path ==='/admin/dashboard'"
            :stats="stats"
        />

        <PendingCompanies v-if="route.path ==='/admin/pending-companies'"
            :pendingCompanies="pendingCompanies"

            @approveCompany="approveCompany"
            @rejectCompany="rejectCompany"
        />

        <PendingDrives v-if="route.path ==='/admin/pending-drives'"
            :pendingDrives="pendingDrives"

            @approveDrive="approveDrive"
            @rejectDrive="rejectDrive"
        />

        <StudentsTable v-if="route.path ==='/admin/students'"
            :students="filteredStudents"
            :studentSearch="studentSearch"

            @toggleStudent="toggleStudent"
            @updateSearch="studentSearch = $event"
        />

        <CompaniesTable v-if="route.path ==='/admin/companies'"
            :companies="filteredCompanies"
            :companySearch="companySearch"

            @updateSearch="companySearch = $event"
            @toggleCompany="toggleCompany"
        />

        <DrivesTable v-if="route.path ==='/admin/drives'"
            :drives="drives"
        />

        <ApplicationsTable v-if="route.path ==='/admin/applications'"
            :applications="applications"
        />

    </div>

</template>

<script setup>

import {ref,computed,onMounted} from "vue"
import {useRoute} from "vue-router"
import { useToast } from "vue-toastification"
import api from "../../services/api"
import Navbar from "../../components/Navbar.vue"
import AdminSidebar from "./AdminSidebar.vue"
import DashboardOverview from "./DashboardOverview.vue"
import PendingCompanies from "./PendingCompanies.vue"
import PendingDrives from "./PendingDrives.vue"
import StudentsTable from "./StudentsTable.vue"
import CompaniesTable from "./CompaniesTable.vue"
import DrivesTable from "./DrivesTable.vue"
import ApplicationsTable from "./ApplicationsTable.vue"

const stats = ref({})
const route = useRoute()
const toast = useToast()
const students = ref([])
const companies = ref([])
const drives = ref([])
const applications = ref([])
const pendingCompanies = ref([])
const pendingDrives = ref([])
const studentSearch = ref("")
const companySearch = ref("")

const filteredStudents = computed(() => {
    const search =studentSearch.value.toLowerCase()
    return students.value.filter(student =>
        student.username?.toLowerCase().includes(search)
        ||
        student.email?.toLowerCase().includes(search)
        ||
        student.branch?.toLowerCase().includes(search)
    )
})

const filteredCompanies = computed(() => {
    const search =companySearch.value.toLowerCase()
    return companies.value.filter(company =>
        company.company_name?.toLowerCase().includes(search)
        ||
        company.username?.toLowerCase().includes(search)
        ||
        company.email?.toLowerCase().includes(search)
    )
})

const loadDashboard = async () => {
    const response =await api.get("/admin/dashboard")
    stats.value =response.data
}

const loadStudents = async () => {
    const response =await api.get("/admin/students")
    students.value =response.data
}

const loadCompanies = async () => {
    const response =await api.get("/admin/companies")
    companies.value =response.data
}

const loadDrives = async () => {
    const response =await api.get("/admin/drives")
    drives.value =response.data

    pendingDrives.value = response.data.filter(drive => drive.status === "Pending")
}

const loadApplications = async () => {
    const response =await api.get("/admin/applications")
    applications.value =response.data
}

const loadPendingCompanies = async () => {
    const response =await api.get("/admin/pending-companies")
    pendingCompanies.value =response.data
}

const approveCompany = async (id) => {
    try {
        await api.put(`/admin/approve-company/${id}`)
        toast.success("Company approved successfully")

        await loadCompanies()
        await loadPendingCompanies()
        await loadDashboard()
        
    } catch {
        toast.error("Failed to approve company")
    }
}

const rejectCompany = async (id) => {
    try {
        await api.put(`/admin/reject-company/${id}`)
        toast.success("Company rejected successfully")

        await loadCompanies()
        await loadPendingCompanies()
        await loadDashboard()
        
    } catch {
        toast.error("Failed to reject company")
    }
}

const approveDrive = async (id) => {
    try {
        await api.put(`/admin/approve-drive/${id}`)
        toast.success("Drive approved successfully")

        await loadDrives()
        await loadDashboard()

    } catch {
        toast.error("Failed to approve drive")
    }
}

const rejectDrive = async (id) => {
    try {
        await api.put(`/admin/reject-drive/${id}`)
        toast.success("Drive rejected successfully")

        await loadDrives()
        await loadDashboard()

    } catch {
        toast.error("Failed to reject drive")
    }
}

const toggleStudent = async (id) => {
    try {
        await api.put(`/admin/toggle-student/${id}`)

        toast.success("Student status updated")
        await loadStudents()
        await loadDashboard()

    } catch {
        toast.error("Failed to update student")
    }
}

const toggleCompany = async (id) => {
    try {
        await api.put(`/admin/toggle-company/${id}`)

        toast.success("Company status updated successfully")
        await loadCompanies()
        await loadDashboard()

    } catch (error) {
        toast.error("Failed to update company status")
    }
}

onMounted(async () => {
    await Promise.all([
        loadDashboard(),
        loadStudents(),
        loadCompanies(),
        loadDrives(),
        loadPendingCompanies(),
        loadApplications()
    ])
})

</script>




