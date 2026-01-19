"""Microsoft Word (DOCX) document loader."""

from typing import List, Optional

from docx import Document as DocxDocument

from docschemas import Anchor, Block, Document

from ..anchors import make_block_id
from ..normalize import normalize_text


def load_docx(path: str, *, source: Optional[str] = None) -> Document:
    """Load DOCX document.
    
    Extracts paragraphs and detects headings via paragraph styles.
    Maintains hierarchical section_path based on heading levels.
    
    Args:
        path: Path to DOCX file
        source: Optional source identifier (defaults to path)
        
    Returns:
        Structured Document
    """
    d = DocxDocument(path)
    
    section_path: List[str] = []
    blocks: List[Block] = []
    block_index = 0
    
    for para in d.paragraphs:
        text = normalize_text(para.text)
        if not text:
            continue
        
        style = (para.style.name or "").lower()
        is_heading = style.startswith("heading")
        
        if is_heading:
            # Parse heading level from style name (e.g., "Heading 1", "Heading 2")
            level = 1
            for token in style.split():
                if token.isdigit():
                    level = int(token)
                    break
            
            # Update section path
            section_path[:] = section_path[: level - 1]
            section_path.append(text)
            
            block_id = make_block_id(
                kind="heading",
                page=None,
                section_path=tuple(section_path),
                text=text
            )
            
            anchor = Anchor(
                page=None,
                section_path=tuple(section_path),
                kind="heading",
                block_index=block_index,
                block_id=block_id,
            )
            
            blocks.append(Block(
                type="heading",
                text=text,
                anchor=anchor,
                meta={"level": level, "style": para.style.name}
            ))
        else:
            # Regular paragraph
            block_id = make_block_id(
                kind="paragraph",
                page=None,
                section_path=tuple(section_path),
                text=text
            )
            
            anchor = Anchor(
                page=None,
                section_path=tuple(section_path),
                kind="paragraph",
                block_index=block_index,
                block_id=block_id,
            )
            
            blocks.append(Block(
                type="paragraph",
                text=text,
                anchor=anchor,
                meta={"style": para.style.name}
            ))
        
        block_index += 1
    
    return Document(
        source=source or path,
        meta={"format": "docx"},
        blocks=blocks
    )
