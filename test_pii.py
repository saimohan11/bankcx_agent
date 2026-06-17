from guardrails.pii_masking import (
    PIIMasking
)

print(
    PIIMasking.mask_mobile(
        "9876543210"
    )
)

print(
    PIIMasking.mask_email(
        "john@gmail.com"
    )
)