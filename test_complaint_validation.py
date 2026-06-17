from guardrails.complaint_validation import (
    ComplaintValidation
)

validator = ComplaintValidation()

result = validator.validate(
    customer_id=1001,
    txn_id="TXN100324"
)

print(result)