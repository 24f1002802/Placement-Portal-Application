<template>
    <div>
        <div class="row mb-4">
            <div class="col-lg-4 col-md-6 mb-4">
                <div
                    class="
                        card
                        shadow-sm
                        p-4
                        dashboard-card
                        h-100
                    "
                >
                    <div
                        class="
                            d-flex
                            justify-content-between
                            align-items-center
                            mb-4
                        "
                    >

                        <h5 class="mb-0">Students</h5>

                        <i
                            class="
                                bi
                                bi-people-fill
                                text-primary
                                fs-3
                            "
                        ></i>

                    </div>

                    <div class="stats-item">
                        <span>Total Students</span>
                        <strong>{{ stats.total_students }}</strong>
                    </div>


                    <div class="stats-item">
                        <span class="text-success"> Active Students</span>
                        <strong class="text-success">{{ stats.active_students }}</strong>
                    </div>


                    <div class="stats-item">
                        <span class="text-danger"> Blocked Students</span>
                        <strong class="text-danger">{{ stats.blocked_students }}</strong>
                    </div>

                </div>

            </div>

            <div class="col-lg-4 col-md-6 mb-4">
                <div
                    class="
                        card
                        shadow-sm
                        p-4
                        dashboard-card
                        h-100
                    "
                >

                    <div
                        class="
                            d-flex
                            justify-content-between
                            align-items-center
                            mb-4
                        "
                    >

                        <h5 class="mb-0">Companies</h5>
                        <i
                            class="
                                bi
                                bi-buildings-fill
                                text-warning
                                fs-3
                            "
                        ></i>

                    </div>

                    <div class="stats-item">
                        <span>Total Companies</span>
                        <strong>{{ stats.total_companies }}</strong>
                    </div>

                    <div class="stats-item">
                        <span class="text-success">Active Companies</span>
                        <strong class="text-success">{{ stats.active_companies }}</strong>
                    </div>

                    <div class="stats-item">
                        <span class="text-warning">Pending Companies</span>
                        <strong class="text-warning">
                            {{ stats.pending_companies }}
                        </strong>
                    </div>

                    <div class="stats-item">
                        <span class="text-danger">Rejected Companies</span>
                        <strong class="text-danger">
                            {{ stats.rejected_companies }}
                        </strong>
                    </div>
                    
                    <div class="stats-item">
                        <span class="text-danger">Blocked Companies</span>
                        <strong class="text-danger">{{ stats.blocked_companies }}</strong>
                    </div>
                </div>
            </div>


            <div class="col-lg-4 col-md-6 mb-4">
                <div
                    class="
                        card
                        shadow-sm
                        p-4
                        dashboard-card
                        h-100
                    "
                >

                    <div
                        class="
                            d-flex
                            justify-content-between
                            align-items-center
                            mb-4
                        "
                    >

                        <h5 class="mb-0">Drives</h5>

                        <i
                            class="
                                bi
                                bi-briefcase-fill
                                text-success
                                fs-3
                            "
                        ></i>
                    </div>

                    <div class="stats-item">
                        <span>Total Drives </span>
                        <strong>{{ stats.total_drives }}</strong>
                    </div>

                    <div class="stats-item">
                        <span class="text-success">Active Drives</span>
                        <strong class="text-success">{{ stats.active_drives }}</strong>
                    </div>

                    <div class="stats-item">
                        <span class="text-secondary">Expired Drives</span>
                        <strong class="text-secondary">{{ stats.expired_drives }}</strong>
                    </div>

                    <div class="stats-item">
                        <span class="text-warning">Pending Drives</span>
                        <strong class="text-warning">{{ stats.pending_drives }}</strong>
                    </div>

                    <div class="stats-item">
                        <span class="text-danger">Rejected Drives</span>
                        <strong class="text-danger">{{ stats.rejected_drives }}</strong>
                    </div>
                </div>
            </div>
        </div> 

    </div>
</template>


<script setup>

const props = defineProps({
    stats: {
        type: Object,
        required: true
    }
})

</script>