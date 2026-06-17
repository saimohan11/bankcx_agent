import chromadb

from config.settings import CHROMA_DB_PATH

from utils.logger import get_logger

logger = get_logger("VectorStore")


class VectorStore:

    def __init__(self):

        self.client = chromadb.PersistentClient(
            path=CHROMA_DB_PATH
        )

        self.collection = self.client.get_or_create_collection(
            name="bank_policies"
        )

    def add_document(
        self,
        doc_id,
        content
    ):
    
        existing = self.collection.get(
            ids=[doc_id]
        )
    
        if existing["ids"]:
    
            logger.info(
                f"Policy already exists: {doc_id}"
            )
    
            return
    
        self.collection.add(
            ids=[doc_id],
            documents=[content]
        )
    
        logger.info(
            f"Added Policy: {doc_id}"
        )

    def search(
        self,
        query,
        top_k=3
    ):

        results = self.collection.query(
            query_texts=[query],
            n_results=top_k
        )

        return results