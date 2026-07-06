import {
    createRouter,
    createWebHistory
} from "vue-router"


import Login from "../views/Login.vue"
import Register from "../views/Register.vue"

import AdminDashboard from "../views/admin/AdminDashboard.vue"
import StudentDashboard from "../views/student/StudentDashboard.vue"
import CompanyDashboard from "../views/company/CompanyDashboard.vue"

const routes = [

    {
        path: "/",
        component: Login
    },

    {
        path: "/register",
        component: Register
    },


    {
        path: "/admin/dashboard",
        component: AdminDashboard,
        meta: {
            requiresAuth: true
        }
    },

    {
        path: "/admin/students",
        component: AdminDashboard,
        meta: {
            requiresAuth: true
        }
    },

    {
        path: "/admin/companies",
        component: AdminDashboard,
        meta: {
            requiresAuth: true
        }
    },

    {
        path: "/admin/drives",
        component: AdminDashboard,
        meta: {
            requiresAuth: true
        }
    },

    {
        path: "/admin/applications",
        component: AdminDashboard,
        meta: {
            requiresAuth: true
        }
    },

    {
        path: "/admin/pending-companies",
        component: AdminDashboard,
        meta: {
            requiresAuth: true
        }
    },
    
    {
        path: "/admin/pending-drives",
        component: AdminDashboard,
        meta: {
            requiresAuth: true
        }
    },

    /* COMPANY */

    {
        path: "/company/dashboard",
        component: CompanyDashboard,
        meta: {
            requiresAuth: true
        }
    },

    {
        path: "/company/profile",
        component: CompanyDashboard,
        meta: {
            requiresAuth: true
        }
    },

    {
        path: "/company/drives",
        component: CompanyDashboard,
        meta: {
            requiresAuth: true
        }
    },

    {
        path: "/company/applications",
        component: CompanyDashboard,
        meta: {
            requiresAuth: true
        }
    },


    {
        path: "/student/dashboard",
        component: StudentDashboard,
        meta: {
            requiresAuth: true
        }
    },

    {
        path: "/student/profile",
        component: StudentDashboard,
        meta: {
            requiresAuth: true
        }
    },

    {
        path: "/student/drives",
        component: StudentDashboard,
        meta: {
            requiresAuth: true
        }
    },

    {
        path: "/student/applications",
        component: StudentDashboard,
        meta: {
            requiresAuth: true
        }
    },

    {
        path: "/student/history",
        component: StudentDashboard,
        meta: {
            requiresAuth: true
        }
    },

    {
        path: "/company/create-drive",
        component: CompanyDashboard,
        meta: {
            requiresAuth: true
        }
    },


    {
        path: "/:pathMatch(.*)*",
        redirect: "/"
    }
]

const router = createRouter({
    history: createWebHistory(),
    routes
})

router.beforeEach((to, from, next) => {
    const token =localStorage.getItem("token")

    if (
        to.meta.requiresAuth &&
        !token
    ) {
        next("/")
    }
    else {
        next()
    }
})

export default router