<template>
    <div class="blocked-wrapper">
        <div class="card blocked-card text-center">

            <div class="mb-4">

                <i
                    class="
                        bi
                        bi-building-x
                        text-danger
                    "
                    style="font-size: 70px;"
                ></i>

            </div>

            <h1 class="text-danger fw-bold mb-4">
                Account Blacklisted
            </h1>

            <p class="fs-5">
                Your company account has been
                blacklisted by admin.
            </p>

            <p class="text-muted mb-4">
                You cannot create drives,
                manage applications,
                or update your company profile
                until your account is activated again.
            </p>

            <button class="btn btn-secondary px-4"
                disabled
            >
                Access Restricted
            </button>
        </div>
    </div>
</template>