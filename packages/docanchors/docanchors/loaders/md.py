"""Markdown document loader."""

import re
from typing import List, Optional

from docschemas import Anchor, Block, Document

from ..anchors import make_block_id
from ..normalize import normalize_text

_HEADING_PATTERN = re.compile(r"^(#{1,6})\s+(.*)$")


def load_md(text: str, *, source: Optional[str] = None) -> Document:
    """Load Markdown document.
    
    Parses headings (# through ######) and paragraphs. Maintains
    hierarchical section_path through the document structure.
    
    Args:
        text: Markdown text content
        source: Optional source identifier (file path)
        
    Returns:
        Structured Document
    """
    t = normalize_text(text)
    lines = t.split("\n")
    
    section_path: List[str] = []
    blocks: List[Block] = []
    buf: List[str] = []
    block_index = 0
    
    def flush_paragraph() -> None:
        """Flush accumulated paragraph buffer to blocks."""
        nonlocal block_index
        if not buf:
            return
        
        p = normalize_text("\n".join(buf))
        block_id = make_block_id(
            kind="paragraph",
            page=None,
            section_path=tuple(section_path),
            text=p
        )
        
        anchor = Anchor(
            page=None,
            section_path=tuple(section_path),
            kind="paragraph",
            block_index=block_index,
            block_id=block_id,
        )
        
        blocks.append(Block(type="paragraph", text=p, anchor=anchor))
        block_index += 1
        buf.clear()
    
    for line in lines:
        m = _HEADING_PATTERN.match(line)
        if m:
            # Flush any pending paragraph
            flush_paragraph()
            
            # Process heading
            level = len(m.group(1))
            title = m.group(2).strip()
            
            # Update section path
            section_path[:] = section_path[: level - 1]
            section_path.append(title)
            
            block_id = make_block_id(
                kind="heading",
                page=None,
                section_path=tuple(section_path),
                text=title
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
                text=title,
                anchor=anchor,
                meta={"level": level}
            ))
            block_index += 1
        else:
            # Accumulate paragraph content
            if line.strip() == "":
                flush_paragraph()
            else:
                buf.append(line)
    
    # Flush any remaining paragraph
    flush_paragraph()
    
    return Document(
        source=source,
        meta={"format": "md"},
        blocks=blocks
    )
