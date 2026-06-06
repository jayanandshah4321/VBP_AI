import re
import logging
from typing import List, Dict

logger = logging.getLogger(__name__)

class TextCleaner:
    def __init__(self):
        """
        Initializes the text cleaner with compiled regular expressions for 
        efficient cleaning of common PDF artifacts and transcript noise.
        """
        # Matches standalone page numbers like "3", "Page 3", "- 3 -" on a single line
        self.re_page_num = re.compile(r"^\s*(?:Page\s*)?-?\s*\d+\s*-?\s*$", flags=re.MULTILINE | re.IGNORECASE)
        
        # Matches "Automatic Zoom" headers
        self.re_auto_zoom = re.compile(r"^\s*Automatic Zoom\s*$", flags=re.MULTILINE | re.IGNORECASE)
        
        # Matches speaker tags like "[Speaker 1]"
        self.re_speaker_tag = re.compile(r"\[Speaker\s*\d+\]", flags=re.IGNORECASE)
        
        # Matches 3 or more consecutive blank lines
        self.re_blank_lines = re.compile(r"\n{3,}")
        
        # Matches multiple spaces or tabs
        self.re_spaces = re.compile(r"[ \t]+")

    def clean_pages(self, pages: List[Dict]) -> str:
        """
        Takes a list of extracted pages (from parser.py), cleans them, 
        and joins them into a single string.
        """
        cleaned_text_blocks = []
        
        for page in pages:
            text = page.get("text", "")
            if text.strip():
                cleaned_text = self._clean_string(text)
                cleaned_text_blocks.append(cleaned_text)
                
        # Join all pages with a double newline
        full_text = "\n\n".join(cleaned_text_blocks)
        
        # Run a final pass to catch any artifacts created by joining pages
        return self._final_pass(full_text)

    def _clean_string(self, text: str) -> str:
        """
        Applies all cleaning rules to a given string.
        """
        # 1. Remove PDF viewer artifacts and page numbers
        text = self.re_page_num.sub("", text)
        text = self.re_auto_zoom.sub("", text)
        
        # 2. Remove speaker tags
        text = self.re_speaker_tag.sub("", text)
        
        # 3. Collapse multiple spaces and tabs (but preserve single newlines for now)
        text = self.re_spaces.sub(" ", text)
        
        return text.strip()

    def _final_pass(self, text: str) -> str:
        """
        A final cleaning pass applied after all pages are joined.
        """
        # Collapse 3+ consecutive newlines down to exactly 2
        text = self.re_blank_lines.sub("\n\n", text)
        
        return text.strip()
