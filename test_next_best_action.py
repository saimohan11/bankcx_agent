from agents.next_best_action_agent import (
    NextBestActionAgent
)

agent = NextBestActionAgent()

transaction = {
    "txn_id": "TXN100324",
    "status": "PENDING",
    "payment_channel": "UPI",
    "failure_reason": "BANK_PROCESSING",
    "amount": 97222.14
}

complaint = {
    "complaint_id": "CMP123",
    "status": "OPEN"
}

policy = """
UPI Pending transactions beyond 24 hours
must be escalated to PAYMENTS team.
"""

response = agent.recommend(
    transaction,
    complaint,
    policy
)

print(response)