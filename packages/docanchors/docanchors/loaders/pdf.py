"""PDF document loader."""

from typing import List, Optional

from pypdf import PdfReader

from docschemas import Anchor, Block, Document

from ..anchors import make_block_id
from ..normalize import normalize_text


def load_pdf(path: str, *, source: Optional[str] = None) -> Document:
    """Load PDF document.
    
    Extracts text from each page and splits into paragraphs on blank lines.
    Each block is tagged with its page number for stable anchoring.
    
    Args:
        path: Path to PDF file
        source: Optional source identifier (defaults to path)
        
    Returns:
        Structured Document
    """
    reader = PdfReader(path)
    blocks: List[Block] = []
    block_index = 0
    
    for page_num, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        text = normalize_text(text)
        
        if not text:
            continue
        
        # Split page into paragraphs on blank lines
        paras = [p.strip() for p in text.split("\n\n") if p.strip()]
        
        for p in paras:
            block_id = make_block_id(
                kind="paragraph",
                page=page_num,
                section_path=(),
                text=p
            )
            
            anchor = Anchor(
                page=page_num,
                section_path=(),
                kind="paragraph",
                block_index=block_index,
                block_id=block_id,
            )
            
            blocks.append(Block(
                type="paragraph",
                text=p,
                anchor=anchor,
                meta={"page": page_num}
            ))
            
            block_index += 1
    
    return Document(
        source=source or path,
        meta={"format": "pdf", "page_count": len(reader.pages)},
        blocks=blocks
    )
