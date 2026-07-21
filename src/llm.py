from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from src.utils.logger import logger
from src.utils.custom_exceptions import LLMError

def GetResponseFromLLM(query, documents_data, prompt_template, llm_model, llm_sampling_temperature):

    try:

        prompt = ChatPromptTemplate.from_template(prompt_template)
        logger.info("Created Chat Prompt Template")

        llm = ChatOpenAI(
            model=llm_model,
            temperature=llm_sampling_temperature
        )
        logger.info("Created LLM")
            
        chain = prompt | llm
        logger.info("Created Pipeline for LLM")

        result = chain.invoke({
                "context": documents_data,
                "question": query
        })
        logger.info("Retrieved Response from LLM")

        return result.content
    
    except Exception as e:
        logger.exception("Issues while retrieving response from the LLM")
        raise LLMError(f"Issues while retrieving response from the LLM. {e}") from e