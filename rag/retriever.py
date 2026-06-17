from pathlib import Path

from config.settings import POLICY_DIR

from rag.vector_store import VectorStore

from utils.logger import get_logger

logger = get_logger("Retriever")


class PolicyRetriever:

    def __init__(self):

        self.vector_store = VectorStore()

    def load_policies(self):

        policy_files = Path(
            POLICY_DIR
        ).glob("*.txt")

        for file_path in policy_files:

            with open(
                file_path,
                "r",
                encoding="utf-8"
            ) as f:

                content = f.read()

            self.vector_store.add_document(
                file_path.stem,
                content
            )

        logger.info(
            "All policies loaded successfully"
        )

    def retrieve(
        self,
        query,
        top_k=3
    ):

        results = self.vector_store.search(
            query,
            top_k
        )

        return results