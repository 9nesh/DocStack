"""Text normalization utilities."""

import re


def normalize_text(text: str) -> str:
    """Normalize text for consistent processing.
    
    Applies:
    - Line ending normalization (CRLF/CR -> LF)
    - Whitespace compression (multiple spaces/tabs -> single space)
    - Blank line compression (3+ newlines -> 2)
    - PDF hyphenation repair (word-\\nword -> wordword)
    - Trim leading/trailing whitespace
    
    Args:
        text: Raw text to normalize
        
    Returns:
        Normalized text
    """
    if text is None:
        return ""
    
    # Normalize line endings
    t = text.replace("\r\n", "\n").replace("\r", "\n")
    
    # Compress horizontal whitespace
    t = re.sub(r"[ \t]+", " ", t)
    
    # Compress excessive blank lines
    t = re.sub(r"\n{3,}", "\n\n", t)
    
    # Fix common PDF hyphenation: "exam-\nple" -> "example"
    t = re.sub(r"(\w)-\n(\w)", r"\1\2", t)
    
    # Trim
    t = t.strip()
    
    return t
