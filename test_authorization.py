from guardrails.authorization import Authorization

print(
    Authorization.is_authorized(
        "CUSTOMER",
        "VIEW_TRANSACTION"
    )
)

print(
    Authorization.is_authorized(
        "CUSTOMER",
        "CLOSE_COMPLAINT"
    )
)

print(
    Authorization.is_authorized(
        "ADMIN",
        "DELETE_EVERYTHING"
    )
)