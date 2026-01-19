"""Document loaders for various formats."""

from .docx import load_docx
from .md import load_md
from .pdf import load_pdf
from .txt import load_txt

__all__ = ["load_pdf", "load_docx", "load_md", "load_txt"]
