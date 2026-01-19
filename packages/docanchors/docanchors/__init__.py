"""Document parsing with stable anchors for PDF/DOCX/MD/TXT."""

from docschemas import Anchor, Block, Document

from .api import load

__version__ = "0.1.0"
__all__ = ["load", "Document", "Block", "Anchor"]
