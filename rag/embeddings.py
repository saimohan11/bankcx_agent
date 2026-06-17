from sentence_transformers import SentenceTransformer

from config.settings import EMBEDDING_MODEL

from utils.logger import get_logger

logger = get_logger("EmbeddingModel")


class EmbeddingModel:

    _model = None

    @classmethod
    def get_model(cls):

        if cls._model is None:

            logger.info(
                f"Loading Embedding Model: {EMBEDDING_MODEL}"
            )

            cls._model = SentenceTransformer(
                EMBEDDING_MODEL
            )

        return cls._model

    @classmethod
    def embed_text(
        cls,
        text: str
    ):

        model = cls.get_model()

        return model.encode(
            text
        ).tolist()