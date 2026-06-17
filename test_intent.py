# test_intent.py

from agents.intent_agent import IntentAgent

agent = IntentAgent()

queries = [

    "My transaction TXN100324 failed",

    "Raise complaint for TXN100324",

    "Show customer 1001 details",

    "What is refund policy",

    "Hello",

    "list my transactions",

    "raise complaint for TXN100001",

    "complaint status CMP123",

    "show status of TXN100001",

    "show my complaints",

    "kill transaction",

    "list my transactions",

    "show status of TXN100001",

    "show my complaints",

    "complaint status CMP100001"

]

for q in queries:

    intent = agent.classify(q)

    print(q)

    print(intent)

    print("-" * 50)