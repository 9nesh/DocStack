"""Test serialization roundtrip for all models."""

import pytest

from docschemas import Anchor, Block, Change, Document, Report


def test_document_roundtrip() -> None:
    """Test Document serialization and deserialization."""
    # Create a document with blocks
    doc = Document(
        source="test.txt",
        meta={"format": "txt", "custom": "value"},
        blocks=[
            Block(
                type="heading",
                text="Introduction",
                anchor=Anchor(
                    kind="heading",
                    block_index=0,
                    block_id="abc123",
                    section_path=("Introduction",),
                ),
                meta={"level": 1}
            ),
            Block(
                type="paragraph",
                text="This is the first paragraph.",
                anchor=Anchor(
                    kind="paragraph",
                    block_index=1,
                    block_id="def456",
                    section_path=("Introduction",),
                    page=1,
                ),
            ),
        ]
    )
    
    # Serialize to dict
    data = doc.to_dict()
    
    # Deserialize back
    doc2 = Document.from_dict(data)
    
    # Verify equality
    assert doc2.source == doc.source
    assert doc2.meta == doc.meta
    assert doc2.schema_version == doc.schema_version
    assert len(doc2.blocks) == len(doc.blocks)
    
    # Check first block
    assert doc2.blocks[0].type == "heading"
    assert doc2.blocks[0].text == "Introduction"
    assert doc2.blocks[0].anchor.block_id == "abc123"
    assert doc2.blocks[0].anchor.section_path == ("Introduction",)
    
    # Check second block
    assert doc2.blocks[1].type == "paragraph"
    assert doc2.blocks[1].anchor.page == 1


def test_empty_document_roundtrip() -> None:
    """Test empty document serialization."""
    doc = Document()
    data = doc.to_dict()
    doc2 = Document.from_dict(data)
    
    assert doc2.source is None
    assert doc2.blocks == []
    assert doc2.meta == {}


def test_report_roundtrip() -> None:
    """Test Report serialization (stub model)."""
    report = Report(
        source_a="v1.pdf",
        source_b="v2.pdf",
        changes=[
            Change(type="add", block_id="new123"),
            Change(type="delete", block_id="old456"),
        ],
        meta={"timestamp": "2026-01-19"}
    )
    
    data = report.model_dump()
    report2 = Report.model_validate(data)
    
    assert report2.source_a == "v1.pdf"
    assert report2.source_b == "v2.pdf"
    assert len(report2.changes) == 2
    assert report2.changes[0].type == "add"


def test_anchor_optional_fields() -> None:
    """Test Anchor with various optional fields."""
    # Minimal anchor
    a1 = Anchor(kind="paragraph", block_index=0, block_id="abc")
    assert a1.page is None
    assert a1.section_path == ()
    assert a1.span is None
    
    # Full anchor
    a2 = Anchor(
        page=5,
        section_path=("Ch1", "Sec1"),
        kind="heading",
        block_index=10,
        block_id="xyz",
        span=(100, 200),
        meta={"custom": "data"}
    )
    
    data = a2.model_dump()
    a3 = Anchor.model_validate(data)
    
    assert a3.page == 5
    assert a3.section_path == ("Ch1", "Sec1")
    assert a3.span == (100, 200)
    assert a3.meta["custom"] == "data"
