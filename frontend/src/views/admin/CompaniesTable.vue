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
            <h3  class="page-title">Companies Details</h3>

            <input
                type="text"
                class="form-control search-box"
                placeholder="Search Company/User/Email"
                :value="companySearch"

                @input="$emit('updateSearch',$event.target.value)"
            />
        </div>

        <div class="table-responsive">
            <table class="table table-bordered table-hover">
                <thead class="table-primary">
                    <tr>
                        <th>ID</th>
                        <th>Username</th>
                        <th>Email</th>
                        <th>Company</th>
                        <th>Website</th>
                        <th>HR Contact</th>
                        <th>Status</th>
                        <th>Access</th>
                        <th>Action</th>
                    </tr>
                </thead>

                <tbody>
                    <tr v-for="company in companies"
                        :key="company.id"
                    >
                        <td>{{ company.id }}</td>
                        <td>{{ company.username }}</td>
                        <td>{{ company.email }}</td>
                        <td>{{ company.company_name }}</td>
                        <td>{{ company.website }}</td>
                        <td>{{ company.hr_contact }}</td>
                        <td>
                            <span class="badge bg-primary">{{company.approval_status}}</span>
                        </td>

                        <td>
                            <span class="badge"
                                :class="
                                    company.is_active
                                    ?
                                    'bg-success'
                                    :
                                    'bg-danger'
                                "
                            >

                                {{
                                    company.is_active
                                    ?
                                    'Active'
                                    :
                                    'Blacklisted'
                                }}
                            </span>
                        </td>
                        <td>
                            <button class="btn btn-sm"
                                :class="
                                    company.is_active
                                    ?
                                    'btn-danger'
                                    :
                                    'btn-success'
                                "

                                @click=" $emit('toggleCompany',company.id)"
                            >

                                {{company.is_active
                                    ?
                                    'Deactivate'
                                    :
                                    'Activate'
                                }}
                            </button>
                        </td>
                    </tr>

                    <tr v-if="companies.length === 0">  
                            <td
                                colspan="9"
                                class="text-center"
                            >
                                No companies found.
                            </td>
                        </tr>
                </tbody>
            </table>
        </div>
    </div>
</template>

<script setup>

defineProps({
    companies: Array,
    companySearch: String
})

defineEmits([
    "toggleCompany",
    "updateSearch"
])

</script>

