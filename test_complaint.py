from tools.complaint_tool import ComplaintTool

tool = ComplaintTool()

print("\nCreating Complaint\n")

complaint_id = tool.create_complaint(
    customer_id=1001,
    txn_id="TXN100324",
    category="PENDING_TRANSACTION"
)

print(
    f"Created: {complaint_id}"
)

print("\nFetching Complaint\n")

print(
    tool.get_complaint(
        complaint_id
    )
)

print("\nEscalating Complaint\n")

tool.escalate_complaint(
    complaint_id
)

print(
    tool.get_complaint(
        complaint_id
    )
)

print("\nClosing Complaint\n")

tool.close_complaint(
    complaint_id,
    "Issue resolved"
)

print(
    tool.get_complaint(
        complaint_id
    )
)