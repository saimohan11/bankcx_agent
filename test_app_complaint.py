from app import BankCXAgent

agent = BankCXAgent()

response = agent.process(
    customer_id=1001,
    query="Raise complaint for TXN100324"
)

print(response)