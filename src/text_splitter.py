from langchain_text_splitters import RecursiveCharacterTextSplitter
from src.utils.logger import logger
from src.utils.custom_exceptions import TextSplitterError

def SplitText(text):

    try:

        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )
        logger.info("Created TextSplitter")

        chunks = text_splitter.split_text(text)
        logger.info("Split Input Text into Smaller Chunks")

        return chunks
    
    except Exception as e:
        logger.exception("Issue while splitting PDF text into chunks")
        raise TextSplitterError(f"Issue while splitting PDF text into chunks: {e}") from e