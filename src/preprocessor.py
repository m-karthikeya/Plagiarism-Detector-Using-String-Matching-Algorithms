#preprocessor
import re
from typing import List

class TextPreprocessor:
    """
    Handles text normalization, cleaning, and tokenization for string matching algorithms.
    """

    @staticmethod
    def clean_text(text: str) -> str:
        """
        Normalizes input text by removing excessive whitespace and converting to lowercase.

        Args:
            text (str): The raw input string.

        Returns:
            str: The normalized, lowercase string.
        """
        if not text:
            return ""
        normalized = re.sub(r'\s+', ' ', text)
        return normalized.strip().lower()

    @staticmethod
    def tokenize_sentences(text: str) -> List[str]:
        """
        Splits text into logical sentence tokens based on standard punctuation.
        Filters out tokens that contain fewer than three words to minimize false positives
        on common grammatical constructs.

        Args:
            text (str): The raw input string.

        Returns:
            List[str]: A list of cleaned sentence tokens.
        """
        if not text:
            return []
        
        raw_sentences = re.split(r'[.!?]', text)
        processed_sentences = []
        
        for sentence in raw_sentences:
            cleaned = sentence.strip().lower()
            if len(cleaned.split()) >= 3:
                processed_sentences.append(cleaned)
                
        return processed_sentences