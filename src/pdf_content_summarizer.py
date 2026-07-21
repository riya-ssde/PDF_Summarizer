from src.pdf_handling import GetPDFText
from src.text_splitter import SplitText
from src.embeddings import GenerateEmbeddings
from src.vector_store import *
from src.llm import GetResponseFromLLM
from src.utils.logger import logger
from src.utils.custom_exceptions import PDFSummarizerError

def SummarizePDFContent(pdf):
        
    try:
                
        pdf_text = GetPDFText(pdf)
        pdf_text_chunks = SplitText(pdf_text)

        model_name = "sentence-transformers/all-MiniLM-L6-v2"
        embeddings = GenerateEmbeddings(model_name)
        vector_store = CreateVectorStore(pdf_text_chunks, embeddings)

        query = "Summarize the content."
        similar_data = GetSimilarData(query, vector_store)

        prompt_template = """
            Answer the question using the context below.
                                                  
            Content: {context}
            Question: {question}
            """
        
        llm_model = "llama3.1:8b"
        llm_sampling_temperature = 0.1

        response = GetResponseFromLLM(query, similar_data, prompt_template, llm_model, llm_sampling_temperature)
        clean_response = response.replace("Here is a summary of the content:", "")
        
        return clean_response
    
    except Exception as e:
        logger.exception("Issues while generating PDF summary")
        raise PDFSummarizerError(f"Issues while generating PDF summary. {e}") from e