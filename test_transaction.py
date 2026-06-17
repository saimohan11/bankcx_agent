from tools.transaction_tool import TransactionTool

tool = TransactionTool()

customer_id = 1001

txns = tool.get_customer_transactions(customer_id)

print(f"\nTransactions for Customer {customer_id}\n")

print(txns)

if txns:

    txn_id = txns[0]["txn_id"]

    print(f"\nTesting Transaction {txn_id}\n")

    txn = tool.get_transaction(
        txn_id,
        customer_id=customer_id
    )

    print(txn)