<template>
    <div class="card shadow p-4">
        <div
            class="
                d-flex
                justify-content-between
                align-items-center
                mb-4
            "
        >
            <h3  class="page-title">Students Details</h3>
            <input
                type="text"
                class="form-control search-box"
                placeholder="Search Student/Email/Branch"
                :value="studentSearch"

                @input="$emit('updateSearch',$event.target.value)" 
            />
        </div>

        <div class="table-responsive">
            <table
                class="
                    table
                    table-bordered
                    table-hover
                "
            >
                <thead class="table-primary">
                    <tr>
                        <th>ID</th>
                        <th>Username</th>
                        <th>Email</th>
                        <th>Branch</th>
                        <th>CGPA</th>
                        <th>Education</th>
                        <th>Resume</th>
                        <th>Status</th>
                        <th>Action</th>
                    </tr>
                </thead>

                <tbody>

                    <tr v-for="student in students"
                        :key="student.id"
                    >
                        <td>{{ student.id }}</td>
                        <td>{{ student.username }}</td>
                        <td>{{ student.email }}</td>
                        <td>{{ student.branch }}</td>
                        <td>{{ student.cgpa }}</td>
                        <td>{{ student.education }}</td>
                        <td>

                            <a v-if="student.resume"
                                :href="`${API_ORIGIN}/uploads/${student.resume}`"
                                target="_blank"
                                class=" btn btn-success btn-sm"
                            >
                                View Resume
                            </a>
                        </td>

                        <td>
                            <span class="badge"
                                :class="
                                    student.is_active
                                    ?
                                    'bg-success'
                                    :
                                    'bg-danger'
                                "
                            >
                                {{
                                    student.is_active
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
                                    student.is_active
                                    ?
                                    'btn-danger'
                                    :
                                    'btn-success'
                                "
                                @click="$emit('toggleStudent',student.id)"
                            >

                                {{
                                    student.is_active
                                    ?
                                    'Deactivate'
                                    :
                                    'Activate'
                                }}
                            </button>
                        </td>
                    </tr>

                    <tr v-if="students.length === 0">
                        <td
                            colspan="9"
                            class="text-center py-4"
                        >
                            No students found.
                        </td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>
</template>


<script setup>

import { API_ORIGIN } from "../../services/api"

defineProps({
    students: Array,
    studentSearch: String
})


defineEmits([
    "toggleStudent",
    "updateSearch"
])

</script>


