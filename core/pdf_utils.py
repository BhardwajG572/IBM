import tempfile
import os
from langchain_community.document_loaders import PyPDFLoader
from core.logger import logger

MAX_FILE_SIZE_MB = 5
MAX_TEXT_LENGTH = 8000

def extract_resume_text(uploaded_file):
    if uploaded_file is None:
        logger.warning("No file provided for extraction")
        return None

    logger.info("Starting resume text extraction")

    # File size validation
    if uploaded_file.size > MAX_FILE_SIZE_MB * 1024 * 1024:
        logger.warning("Uploaded file exceeds size limit (5MB)")
        return "FILE_TOO_LARGE"

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.getvalue())
        tmp_path = tmp.name

    try:
        loader = PyPDFLoader(tmp_path)
        docs = loader.load()

        if not docs:
            logger.warning("PDF loaded but no content extracted")
            return None

        text = "\n\n".join(doc.page_content for doc in docs)
        truncated_text = text[:MAX_TEXT_LENGTH]

        logger.info("Resume extraction successful")
        return truncated_text

    except Exception as e:
        logger.error(f"Resume extraction failed: {str(e)}")
        return None

    finally:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
            logger.info("Temporary file cleaned up")