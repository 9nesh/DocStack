"""Plain text document loader."""

from typing import Optional

from docschemas import Anchor, Block, Document

from ..anchors import make_block_id
from ..normalize import normalize_text


def load_txt(text: str, *, source: Optional[str] = None) -> Document:
    """Load plain text document.
    
    Splits text into paragraphs on blank lines. Each paragraph becomes
    a block with a stable anchor.
    
    Args:
        text: Plain text content
        source: Optional source identifier (file path)
        
    Returns:
        Structured Document
    """
    t = normalize_text(text)
    
    # Split into paragraphs on blank lines
    paras = [p.strip() for p in t.split("\n\n") if p.strip()]
    
    blocks = []
    for i, p in enumerate(paras):
        block_id = make_block_id(
            kind="paragraph",
            page=None,
            section_path=(),
            text=p
        )
        
        anchor = Anchor(
            page=None,
            section_path=(),
            kind="paragraph",
            block_index=i,
            block_id=block_id,
        )
        
        blocks.append(Block(type="paragraph", text=p, anchor=anchor))
    
    return Document(
        source=source,
        meta={"format": "txt"},
        blocks=blocks
    )
