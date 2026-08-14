from pathlib import Path
from pypdf import PdfReader
from .text_cleaner import clean_pages

def load_pdf(file_path: str) -> list[dict]:
    """
    Extract text from a PDF page by page.
    Returns a list containing the file name,
    page number, and cleaned extracted text for each page.
    """   
    reader = PdfReader(file_path) # Opens the PDF   
    file_name = Path(file_path).name # Gets the PDF file name
    pages = []
    
    # Extracting each page separately
    for page_number, page in enumerate(reader.pages, start=1):

        # Extracting the raw text from the current page
        raw_text = page.extract_text() or ""

        # Stores the raw text temporarily so the cleaner can analyze repeated patterns across pages
        pages.append(
            {
                "file_name": file_name,
                "page_number": page_number,
                "raw_text": raw_text,
            }
        )

    # Cleaning all pages together so repeated headers and footers can be detected
    return clean_pages(pages)