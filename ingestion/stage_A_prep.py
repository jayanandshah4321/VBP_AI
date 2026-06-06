import os
import json
import logging
from pathlib import Path
from parser import PDFParser
from cleaner import TextCleaner
from normalizer import TextNormalizer

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("Stage_A_Orchestrator")

# Directory setup
BASE_DIR = Path("/Users/jayanandsameershah/jay")
RAW_PDF_DIR = BASE_DIR / "data" / "raw_pdfs"
CLEANED_JSON_DIR = BASE_DIR / "data" / "cleaned_json"

def process_single_pdf(pdf_path: Path, parser: PDFParser, cleaner: TextCleaner, normalizer: TextNormalizer):
    """
    Processes a single PDF file through the Stage A pipeline.
    """
    output_filename = pdf_path.stem + ".json"
    output_path = CLEANED_JSON_DIR / output_filename
    
    if output_path.exists():
        logger.info(f"Skipping {pdf_path.name} - JSON already exists.")
        return

    logger.info(f"--- Processing {pdf_path.name} ---")
    
    try:
        # Step 1: Parse
        pages = parser.parse(str(pdf_path))
        if not pages:
            logger.warning(f"No text extracted from {pdf_path.name}")
            return
            
        # Step 2: Clean
        cleaned_text = cleaner.clean_pages(pages)
        
        # Step 3: Normalize
        original_text, normalized_text = normalizer.normalize(cleaned_text)
        
        # Simple extraction for basic metadata from first few lines
        first_lines = original_text.split('\n')[:5]
        basic_title = first_lines[0] if first_lines else pdf_path.stem
        
        # Build JSON output
        output_data = {
            "file_name": pdf_path.name,
            "basic_title": basic_title,
            "original_text": original_text,
            "normalized_text": normalized_text,
            "metadata_extracted": False # Flag for Stage B
        }
        
        # Save to JSON
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(output_data, f, indent=2, ensure_ascii=False)
            
        logger.info(f"Successfully saved {output_filename}")
        
    except Exception as e:
        logger.error(f"Failed to process {pdf_path.name}: {e}")

def main():
    logger.info("Starting Phase 1 - Stage A: Data Prep Pipeline")
    
    # Initialize components
    parser = PDFParser(char_density_threshold=50, dpi=300)
    cleaner = TextCleaner()
    normalizer = TextNormalizer()
    
    # Ensure directories exist
    RAW_PDF_DIR.mkdir(parents=True, exist_ok=True)
    CLEANED_JSON_DIR.mkdir(parents=True, exist_ok=True)
    
    # Get all PDF files
    pdf_files = list(RAW_PDF_DIR.glob("*.pdf"))
    logger.info(f"Found {len(pdf_files)} PDF files to process.")
    
    # Process each PDF
    for pdf_path in pdf_files:
        process_single_pdf(pdf_path, parser, cleaner, normalizer)
        
    logger.info("Stage A Pipeline Completed.")

if __name__ == "__main__":
    main()
