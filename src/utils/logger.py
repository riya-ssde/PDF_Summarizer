import logging
from pathlib import Path

def createLogger():

    logger = logging.getLogger("PDF_Summarizer")
    logger.setLevel(logging.INFO)
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(filename)s:%(lineno)d | %(message)s"
    )

    log_file_path = Path("logs/app.log")
    file_handler = logging.FileHandler(log_file_path)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    logger.propagate = False

    return logger

logger = createLogger()