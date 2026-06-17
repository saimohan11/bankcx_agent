from agents.summary_agent import (
    SummaryAgent
)

agent = SummaryAgent()

customer = {
    "customer_id": 1001,
    "customer_name": "Sai"
}

transaction = {
    "txn_id": "TXN100324",
    "status": "PENDING",
    "amount": 97222
}

complaint = {
    "complaint_id": "CMP123",
    "status": "OPEN"
}

nba = {
    "issue":
        "UPI transaction pending beyond SLA",
    "action":
        "Escalate investigation",
    "priority":
        "HIGH",
    "team":
        "PAYMENTS",
    "escalate":
        "YES"
}

resolution = {
    "resolution_status":
        "IN_PROGRESS",
    "assigned_team":
        "PAYMENTS",
    "complaint_status":
        "OPEN",
    "customer_message":
        "We are investigating your transaction."
}

policy_context = """
UPI Pending (overdue): Resolution or reversal within 1 business day.
Complaint acknowledgment: Within 1 business hour.
High-priority escalations: Initial action within 4 business hours.
"""

result = agent.summarize(
    customer,
    transaction,
    complaint,
    nba,
    resolution,
    policy_context
)

print(result)