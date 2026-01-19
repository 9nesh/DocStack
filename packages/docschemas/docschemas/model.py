"""Core data models for document structure and change tracking."""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Tuple

from pydantic import BaseModel, Field

SCHEMA_VERSION = "0.1.0"


class Anchor(BaseModel):
    """Stable anchor for a document block.
    
    An Anchor provides a stable, deterministic identifier for a block of content,
    enabling reliable diff and change tracking across document versions.
    
    Attributes:
        page: Optional page number (1-indexed, primarily for PDFs)
        section_path: Hierarchical path through document structure (e.g., ("Chapter 1", "Section 1.1"))
        kind: Type of content (e.g., "heading", "paragraph", "list_item", "table")
        block_index: Sequential index within the document (0-indexed)
        block_id: Deterministic hash of block content and position
        span: Optional character span within source (start, end)
        meta: Additional metadata (format-specific)
    """

    page: Optional[int] = None
    section_path: Tuple[str, ...] = ()
    kind: str = "paragraph"
    block_index: int = 0
    block_id: str = ""
    span: Optional[Tuple[int, int]] = None
    meta: Dict[str, Any] = Field(default_factory=dict)


class Block(BaseModel):
    """A single block of content within a document.
    
    Attributes:
        type: Block type (heading, paragraph, list_item, table, caption, etc.)
        text: The textual content of the block
        anchor: Stable anchor for this block
        meta: Additional metadata (e.g., formatting, style information)
    """

    type: str
    text: str
    anchor: Anchor
    meta: Dict[str, Any] = Field(default_factory=dict)


class Document(BaseModel):
    """A structured document composed of blocks.
    
    This is the primary output format for document parsing and the input
    format for diff and AI operations.
    
    Attributes:
        source: Original file path or identifier
        meta: Document-level metadata (format, page count, etc.)
        blocks: Ordered list of content blocks
        schema_version: Version of the schema for forward compatibility
    """

    source: Optional[str] = None
    meta: Dict[str, Any] = Field(default_factory=dict)
    blocks: List[Block] = Field(default_factory=list)
    schema_version: str = SCHEMA_VERSION

    def to_dict(self) -> Dict[str, Any]:
        """Serialize to dictionary."""
        return self.model_dump()

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> Document:
        """Deserialize from dictionary."""
        return cls.model_validate(data)


# Stubs for future diff/report functionality
class Change(BaseModel):
    """Represents a single change between document versions.
    
    NOTE: This is a stub for future implementation in docdiff.
    
    Attributes:
        type: Change type (add, delete, modify, move)
        block_id: ID of the affected block
        meta: Additional change metadata
    """

    type: str  # add, delete, modify, move
    block_id: str
    meta: Dict[str, Any] = Field(default_factory=dict)


class Report(BaseModel):
    """Report of changes between two document versions.
    
    NOTE: This is a stub for future implementation in docdiff.
    
    Attributes:
        source_a: Identifier for first document
        source_b: Identifier for second document
        changes: List of detected changes
        meta: Report metadata (timestamp, config, etc.)
        schema_version: Schema version for forward compatibility
    """

    source_a: Optional[str] = None
    source_b: Optional[str] = None
    changes: List[Change] = Field(default_factory=list)
    meta: Dict[str, Any] = Field(default_factory=dict)
    schema_version: str = SCHEMA_VERSION
