from pypdf import PdfReader
from src.utils.logger import logger
from src.utils.custom_exceptions import PDFHandlingError

def GetPDFText(pdf):

    try:

        pdf_text = ""

        if pdf is not None:

            pdf_reader = PdfReader(pdf)
            logger.info("Initialized PdfReader Object")
            
            for page in pdf_reader.pages:
                pdf_text += page.extract_text()
            logger.info("Extracted Text from PDF")

        return pdf_text
    
    except Exception as e:
        logger.exception("Issues while reading PDF")
        raise PDFHandlingError(f"Issues while reading PDF: {e}") from e