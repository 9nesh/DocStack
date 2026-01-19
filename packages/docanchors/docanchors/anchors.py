"""Anchor generation utilities."""

import hashlib
from typing import Optional, Tuple

from .normalize import normalize_text


def make_block_id(
    *,
    kind: str,
    page: Optional[int],
    section_path: Tuple[str, ...],
    text: str
) -> str:
    """Generate deterministic block ID from block properties.
    
    The block ID is a SHA1 hash of:
    - Block kind (heading, paragraph, etc.)
    - Page number (if applicable)
    - Section path (hierarchical location)
    - Normalized text content
    
    This ensures the same content in the same location always produces
    the same ID, enabling reliable diff tracking.
    
    Args:
        kind: Block kind (heading, paragraph, etc.)
        page: Optional page number
        section_path: Hierarchical section path
        text: Block text content
        
    Returns:
        40-character hex SHA1 hash
    """
    nt = normalize_text(text)
    page_str = str(page) if page is not None else ""
    section_str = "/".join(section_path)
    
    base = f"{kind}|{page_str}|{section_str}|{nt}"
    return hashlib.sha1(base.encode("utf-8")).hexdigest()
