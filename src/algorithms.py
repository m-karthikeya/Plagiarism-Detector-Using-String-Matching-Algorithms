#algorithms
class StringMatching:
    """
    Provides static methods for various string matching algorithms.
    """

    @staticmethod
    def naive_search(text: str, pattern: str) -> bool:
        """
        Executes a brute-force string matching algorithm.

        Args:
            text (str): The corpus text to search within.
            pattern (str): The substring to search for.

        Returns:
            bool: True if the pattern exists in the text, False otherwise.
        """
        n = len(text)
        m = len(pattern)
        
        if m == 0 or m > n:
            return False

        for i in range(n - m + 1):
            j = 0
            while j < m and text[i + j] == pattern[j]:
                j += 1
            if j == m:
                return True
        return False

    @staticmethod
    def kmp_search(text: str, pattern: str) -> bool:
        """
        Executes the Knuth-Morris-Pratt (KMP) string matching algorithm.

        Args:
            text (str): The corpus text to search within.
            pattern (str): The substring to search for.

        Returns:
            bool: True if the pattern exists in the text, False otherwise.
        """
        m = len(pattern)
        n = len(text)
        
        if m == 0 or m > n:
            return False
            
        lps = [0] * m
        length = 0
        i = 1
        
        # Build Longest Prefix Suffix (LPS) array
        while i < m:
            if pattern[i] == pattern[length]:
                length += 1
                lps[i] = length
                i += 1
            else:
                if length != 0:
                    length = lps[length - 1]
                else:
                    lps[i] = 0
                    i += 1
                    
        i = 0
        j = 0
        
        # Traverse text using LPS to avoid redundant evaluations
        while i < n:
            if pattern[j] == text[i]:
                i += 1
                j += 1
            if j == m:
                return True
            elif i < n and pattern[j] != text[i]:
                if j != 0:
                    j = lps[j - 1]
                else:
                    i += 1
        return False

    @staticmethod
    def rabin_karp_search(text: str, pattern: str) -> bool:
        """
        Executes the Rabin-Karp string matching algorithm utilizing a rolling hash.

        Args:
            text (str): The corpus text to search within.
            pattern (str): The substring to search for.

        Returns:
            bool: True if the pattern exists in the text, False otherwise.
        """
        d = 256
        q = 101
        m = len(pattern)
        n = len(text)
        
        if m == 0 or m > n:
            return False
            
        p = 0
        t = 0
        h = 1
        
        # Compute multiplier for the most significant character window
        for i in range(m - 1):
            h = (h * d) % q
            
        # Compute initial hash values for pattern and first text window
        for i in range(m):
            p = (d * p + ord(pattern[i])) % q
            t = (d * t + ord(text[i])) % q
            
        for i in range(n - m + 1):
            if p == t:
                match = True
                for j in range(m):
                    if text[i + j] != pattern[j]:
                        match = False
                        break
                if match:
                    return True
                    
            # Compute rolling hash for next window
            if i < n - m:
                t = (d * (t - ord(text[i]) * h) + ord(text[i + m])) % q
                if t < 0:
                    t = t + q
        return False