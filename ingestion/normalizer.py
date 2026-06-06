import re
import logging
from typing import Dict, Tuple

logger = logging.getLogger(__name__)

class TextNormalizer:
    def __init__(self, custom_dict: Dict[str, str] = None):
        """
        Initializes the text normalizer. It uses a predefined dictionary to 
        correct common transcription errors in spiritual/ISKCON terminology.
        
        Args:
            custom_dict: Optional override for the normalization dictionary.
        """
        # Default dictionary of common transcription errors -> correct terms
        self.normalization_dict = {
            "Shila Prabhupada": "Srila Prabhupada",
            "Srila Prabhupad": "Srila Prabhupada",
            "vrindaban": "vrindavan",
            "brindavan": "vrindavan",
            "gopinat": "gopinath",
            "kirtana": "kirtan",
            "radhanath": "radhanath", # usually fine but for consistency
            "aishwarya": "opulence", # sometimes helpful if mis-transcribed
            # We can add hundreds of terms here as we analyze more data
        }
        
        if custom_dict:
            self.normalization_dict.update(custom_dict)
            
        # Compile a regex that matches any of the keys in a case-insensitive way.
        # \b ensures we only match whole words. We escape the keys to handle any special chars.
        pattern = r'\b(' + '|'.join(re.escape(k) for k in self.normalization_dict.keys()) + r')\b'
        self.re_normalize = re.compile(pattern, flags=re.IGNORECASE)
        
        # Create a lowercase mapping for the replacement function
        self.lower_mapping = {k.lower(): v for k, v in self.normalization_dict.items()}

    def normalize(self, text: str) -> Tuple[str, str]:
        """
        Applies the dictionary replacements to the text.
        
        Returns:
            Tuple[str, str]: (original_text, normalized_text)
            The architecture specifies we must keep the original for display
            and the normalized version for embedding/LLM tasks.
        """
        original_text = text
        
        def _replace_func(match):
            matched_str = match.group(0)
            # Look up the lowercase version of the match in our mapping
            replacement = self.lower_mapping.get(matched_str.lower(), matched_str)
            # Maintain the original casing if possible, or just use the exact replacement string
            if matched_str.istitle():
                return replacement.title()
            elif matched_str.isupper():
                return replacement.upper()
            return replacement

        normalized_text = self.re_normalize.sub(_replace_func, text)
        
        if original_text != normalized_text:
            logger.info("Normalization applied changes to the text.")
            
        return original_text, normalized_text
