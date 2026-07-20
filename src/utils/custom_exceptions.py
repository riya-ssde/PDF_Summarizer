class PDFSummarizerError(Exception):
    """Base exception for the project."""
    pass

class PDFHandlingError(PDFSummarizerError):
    pass

class TextSplitterError(PDFSummarizerError):
    pass

class EmbeddingError(PDFSummarizerError):
    pass

class VectorStoreError(PDFSummarizerError):
    pass

class LLMError(PDFSummarizerError):
    pass

class ConfigurationError(PDFSummarizerError):
    pass