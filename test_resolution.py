from agents.resolution_agent import (
    ResolutionAgent
)

agent = ResolutionAgent()

transaction = {
    "txn_id": "TXN100324",
    "status": "PENDING",
    "payment_channel": "UPI",
    "amount": 97222
}

complaint = {
    "complaint_id": "CMP123",
    "status": "OPEN"
}

nba = {
    "issue":
        "UPI transaction is pending beyond the allowed SLA.",
    "action":
        "Escalate transaction investigation.",
    "priority":
        "HIGH",
    "team":
        "PAYMENTS",
    "escalate":
        "YES"
}

policy = """
UPI pending transactions
beyond 24 hours must be
escalated to PAYMENTS team.
"""

result = agent.resolve(
    transaction,
    complaint,
    nba,
    policy
)

print(result)