from langchain_huggingface import HuggingFaceEmbeddings
from src.utils.logger import logger
from src.utils.custom_exceptions import EmbeddingError

def GenerateEmbeddings(model_name):

    try:

        embeddings = HuggingFaceEmbeddings(
            model_name = model_name
        )

        logger.info("Generated Embeddings")

        return embeddings
    
    except Exception as e:
        logger.exception("Issues while generating embeddings")
        raise EmbeddingError(f"Issues while generating embeddings. {e}") from e