import pdfplumber
from pdf2image import convert_from_path
import pytesseract
import logging
import os
from typing import List, Dict

logger = logging.getLogger(__name__)

class PDFParser:
    def __init__(self, char_density_threshold: int = 50, dpi: int = 300):
        """
        Initializes the PDF parser with a fallback to OCR if the average 
        characters per page is below a certain threshold (default 50).
        """
        self.char_density_threshold = char_density_threshold
        self.dpi = dpi

    def parse(self, pdf_path: str) -> List[Dict]:
        """
        Parses a PDF file and returns a list of dictionaries containing
        page numbers and extracted text.
        """
        if not os.path.exists(pdf_path):
            raise FileNotFoundError(f"PDF file not found: {pdf_path}")

        logger.info(f"Parsing {pdf_path}...")
        extracted_pages = []
        total_chars = 0
        num_pages = 0

        # Primary extraction using pdfplumber
        try:
            with pdfplumber.open(pdf_path) as pdf:
                num_pages = len(pdf.pages)
                for i, page in enumerate(pdf.pages):
                    text = page.extract_text()
                    if text:
                        extracted_pages.append({"page_num": i + 1, "text": text})
                        total_chars += len(text)
                    else:
                        extracted_pages.append({"page_num": i + 1, "text": ""})
        except Exception as e:
            logger.error(f"Error parsing {pdf_path} with pdfplumber: {e}")
            # If pdfplumber completely fails, we force OCR
            return self._ocr_fallback(pdf_path)

        if num_pages == 0:
            logger.warning(f"No pages found in {pdf_path}")
            return []

        avg_chars_per_page = total_chars / num_pages
        logger.info(f"Extracted {total_chars} chars across {num_pages} pages (Avg: {avg_chars_per_page:.2f}/page)")

        # Check if we need to fallback to OCR (scanned PDF)
        if avg_chars_per_page < self.char_density_threshold:
            logger.warning(f"Avg chars/page ({avg_chars_per_page:.2f}) < {self.char_density_threshold}. Triggering OCR fallback.")
            return self._ocr_fallback(pdf_path)

        return extracted_pages

    def _ocr_fallback(self, pdf_path: str) -> List[Dict]:
        """
        Uses pytesseract and pdf2image to extract text from a scanned PDF.
        """
        logger.info(f"Running OCR fallback on {pdf_path} at {self.dpi} DPI...")
        extracted_pages = []
        try:
            # Convert PDF to list of images
            images = convert_from_path(pdf_path, dpi=self.dpi)
            
            for i, image in enumerate(images):
                # Extract text using tesseract
                text = pytesseract.image_to_string(image)
                extracted_pages.append({"page_num": i + 1, "text": text.strip()})
            
            logger.info(f"OCR completed successfully for {len(images)} pages.")
        except Exception as e:
            logger.error(f"OCR fallback failed for {pdf_path}: {e}")
            raise

        return extracted_pages
