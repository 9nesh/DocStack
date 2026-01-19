"""Optional AI augmentations for document diff."""

from .aligner import ai_align
from .summarize import summarize_changes

__version__ = "0.1.0"
__all__ = ["ai_align", "summarize_changes"]
