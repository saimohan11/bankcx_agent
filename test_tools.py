from tools.customer_tool import CustomerTool
from tools.transaction_tool import TransactionTool
from tools.complaint_tool import ComplaintTool

customer_tool = CustomerTool()
transaction_tool = TransactionTool()
complaint_tool = ComplaintTool()

print(customer_tool.get_customer(1001))

print(
    transaction_tool.get_transaction(
        "TXN1002",
        customer_id=1001
    )
)

cid = complaint_tool.create_complaint(
    1001,
    "TXN1002",
    "UPI_FAILURE"
)

print("Created:", cid)

print(
    complaint_tool.get_complaint(cid)
)