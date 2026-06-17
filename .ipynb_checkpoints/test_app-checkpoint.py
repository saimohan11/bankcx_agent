from app import BankCXAgent

agent = BankCXAgent()


response = agent.process(
    1002,
"raise a complaint for transaction TXN100118"
)

print("\n")
print(response)
print("\n")