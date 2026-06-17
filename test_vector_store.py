# test_vector_store.py

from rag.vector_store import VectorStore

db = VectorStore()

results = db.search(
    "failed upi payment"
)

print(results)