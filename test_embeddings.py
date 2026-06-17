# test_embeddings.py

from rag.embeddings import EmbeddingModel

vector = EmbeddingModel.embed_text(
    "UPI transaction failed due to bank timeout"
)

print(type(vector))
print(len(vector))