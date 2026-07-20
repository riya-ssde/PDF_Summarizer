from langchain_chroma import Chroma
from src.utils.logger import logger
from src.utils.custom_exceptions import VectorStoreError

def CreateVectorStore(chunks, embeddings):

    try:

        vector_store = Chroma.from_documents(
            documents=chunks,
            embedding=embeddings
        )

        logger.info("Created a Chroma Vector Store from Chunks")

        return vector_store
    
    except Exception as e:
        raise VectorStoreError(f"Issues while creating Chroma vector store: {e}") from e

def GetSimilarData(query, vector_store):

    try:

        documents = vector_store.similarity_search(query)
        logger.info("Retrieved the Documents from the Vector Store that are Most Related to the provided Query")

        documents_data = "\n\n".join(
            doc.page_content
            for doc in documents
        )
        logger.info("Consolidated Text from all Documents")

        return documents_data
    
    except Exception as e:
        logger.exception("Issues while retrieving the documents from the vector store that are most related to the provided query")
        raise VectorStoreError(f"Issues while retrieving the documents from the vector store that are most related to the provided query: {e}") from e