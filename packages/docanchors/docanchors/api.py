"""Main API for document loading."""

from __future__ import annotations

from pathlib import Path
from typing import Optional

from docschemas import Document

from .loaders.docx import load_docx
from .loaders.md import load_md
from .loaders.pdf import load_pdf
from .loaders.txt import load_txt


def load(path: str, *, format: Optional[str] = None) -> Document:
    """Load a document from file.
    
    Automatically detects format from file extension unless explicitly provided.
    
    Supported formats:
    - PDF (.pdf)
    - Microsoft Word (.docx)
    - Markdown (.md, .markdown)
    - Plain text (.txt)
    
    Args:
        path: Path to document file
        format: Optional explicit format override (pdf, docx, md, txt)
        
    Returns:
        Structured Document with stable anchors
        
    Raises:
        ValueError: If format is unsupported
        FileNotFoundError: If file doesn't exist
        
    Example:
        >>> doc = load("report.pdf")
        >>> print(f"Found {len(doc.blocks)} blocks")
        >>> print(doc.blocks[0].anchor.block_id)
    """
    p = Path(path)
    
    if not p.exists():
        raise FileNotFoundError(f"File not found: {path}")
    
    # Determine format
    fmt = (format or p.suffix.lower().lstrip(".")).strip()
    
    if fmt == "pdf":
        return load_pdf(str(p), source=str(p))
    elif fmt == "docx":
        return load_docx(str(p), source=str(p))
    elif fmt in ("md", "markdown"):
        return load_md(p.read_text(encoding="utf-8"), source=str(p))
    elif fmt in ("txt", ""):
        return load_txt(p.read_text(encoding="utf-8"), source=str(p))
    else:
        raise ValueError(f"Unsupported format: {fmt}")
