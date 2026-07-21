import os
import streamlit as st
from dotenv import load_dotenv
from src.pdf_content_summarizer import SummarizePDFContent
from src.utils.logger import logger
from src.utils.custom_exceptions import *

def UIBuilder():

    try:

        os.makedirs("logs", exist_ok=True)
        with open("logs/app.log", "w"): # Clean the log file.
            pass

        logger.info("Welcome to the PDF Summarizer.")

        load_dotenv()

        api_key = os.getenv("OPENAI_API_KEY")

        if not api_key:
            raise ConfigurationError(
                "OPENAI_API_KEY is missing."
            )

        st.set_page_config(
            page_title="PDF Summarizer",
            page_icon=":pdf:"
        )

        st.title("PDF Summarizer")
        st.write("Summarize your PDF documents in just a few seconds for free.")
        
        st.divider()

        pdf_file = st.file_uploader("Upload your PDF Document", type="pdf")

        if pdf_file:
            st.success("PDF Uploaded")

        submit = st.button("Generate Summary")

        if submit:

            summary = SummarizePDFContent(pdf_file)

            st.subheader("Summary:")
            st.write(summary)

    except ConfigurationError as e:
        st.error(str(e))
    
    except PDFHandlingError as e:
        st.error(str(e))

    except TextSplitterError as e:
        st.error(str(e))

    except EmbeddingError as e:
        st.error(str(e))

    except VectorStoreError as e:
        st.error(str(e))

    except LLMError as e:
        st.error(str(e))

    except Exception as e:
        st.error(f"An unexpected error occurred: {e}")

if __name__ == '__main__':
    UIBuilder()