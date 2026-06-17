from app import BankCXAgent

agent = BankCXAgent()

queries = [
    "Show transactions",
    "is there any complaints?"
]

for q in queries:
    print("\nQuery:", q)
    print(agent.process(1002, q))