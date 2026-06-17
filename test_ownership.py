from guardrails.ownership_check import (
    OwnershipCheck
)

txn = {
    "sender_customer_id": 1001
}

print(
    OwnershipCheck.verify(
        1001,
        txn
    )
)

print(
    OwnershipCheck.verify(
        1002,
        txn
    )
)