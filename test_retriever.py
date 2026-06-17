# test_retriever.py

from rag.retriever import PolicyRetriever

retriever = PolicyRetriever()

retriever.load_policies()

results = retriever.retrieve(
    "UPI transaction failed due to bank timeout"
)

print(results["documents"])