#detector
import os
from typing import List, Tuple, Dict, Any
from src.preprocessor import TextPreprocessor
from src.algorithms import StringMatching

class PlagiarismDetector:
    """
    Orchestrates the file reading, preprocessing, string matching, and reporting
    for plagiarism detection, returning structured data for UI integration.
    """

    def __init__(self, algorithm: str = 'KMP') -> None:
        self.algorithm = algorithm

    def _read_document(self, filepath: str) -> str:
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Document not found at specified path: {filepath}")
            
        with open(filepath, 'r', encoding='utf-8') as file:
            return file.read()

    def analyze(self, source_path: str, suspect_path: str) -> Dict[str, Any]:
        """
        Executes the plagiarism detection pipeline and returns structured results.
        """
        source_text = self._read_document(source_path)
        suspect_text = self._read_document(suspect_path)

        clean_source = TextPreprocessor.clean_text(source_text)
        suspect_sentences = TextPreprocessor.tokenize_sentences(suspect_text)

        total_words = len(suspect_text.split())
        plagiarized_words = 0
        copied_segments = []

        for sentence in suspect_sentences:
            is_match = False
            
            if self.algorithm == 'KMP':
                is_match = StringMatching.kmp_search(clean_source, sentence)
            elif self.algorithm == 'Rabin-Karp':
                is_match = StringMatching.rabin_karp_search(clean_source, sentence)
            elif self.algorithm == 'Naive':
                is_match = StringMatching.naive_search(clean_source, sentence)
            else:
                raise ValueError(f"Unsupported algorithm specified: {self.algorithm}")

            if is_match:
                copied_segments.append(sentence)
                plagiarized_words += len(sentence.split())

        similarity_score = (plagiarized_words / total_words) * 100 if total_words > 0 else 0.0

        return {
            "algorithm": self.algorithm,
            "score": min(similarity_score, 100.0),
            "matches": copied_segments
        }