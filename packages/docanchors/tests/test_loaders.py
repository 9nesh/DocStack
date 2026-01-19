"""Test individual document loaders."""

import tempfile
from pathlib import Path

import pytest

from docanchors import load


def test_txt_loader() -> None:
    """Test plain text loader."""
    text = """First paragraph.

Second paragraph with
multiple lines.

Third paragraph."""
    
    with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
        f.write(text)
        temp_path = f.name
    
    try:
        doc = load(temp_path)
        
        assert doc.source == temp_path
        assert doc.meta["format"] == "txt"
        assert len(doc.blocks) == 3
        
        # Check first paragraph
        assert doc.blocks[0].type == "paragraph"
        assert doc.blocks[0].text == "First paragraph."
        assert doc.blocks[0].anchor.kind == "paragraph"
        assert doc.blocks[0].anchor.block_index == 0
        assert doc.blocks[0].anchor.page is None
        
        # Check second paragraph (should have normalized line breaks)
        assert "multiple lines" in doc.blocks[1].text
        
    finally:
        Path(temp_path).unlink()


def test_md_loader_headings() -> None:
    """Test Markdown loader with heading hierarchy."""
    markdown = """# Level 1

Intro paragraph.

## Level 2A

Content A.

### Level 3

Nested content.

## Level 2B

Content B."""
    
    with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False) as f:
        f.write(markdown)
        temp_path = f.name
    
    try:
        doc = load(temp_path)
        
        assert doc.meta["format"] == "md"
        
        # Find headings
        headings = [b for b in doc.blocks if b.type == "heading"]
        assert len(headings) == 4
        
        # Check heading levels
        assert headings[0].meta["level"] == 1
        assert headings[0].text == "Level 1"
        assert headings[0].anchor.section_path == ("Level 1",)
        
        assert headings[1].meta["level"] == 2
        assert headings[1].text == "Level 2A"
        assert headings[1].anchor.section_path == ("Level 1", "Level 2A")
        
        assert headings[2].meta["level"] == 3
        assert headings[2].anchor.section_path == ("Level 1", "Level 2A", "Level 3")
        
        # Level 2B should reset the path
        assert headings[3].anchor.section_path == ("Level 1", "Level 2B")
        
        # Check paragraphs have correct section paths
        paras = [b for b in doc.blocks if b.type == "paragraph"]
        assert paras[0].anchor.section_path == ("Level 1",)
        assert paras[1].anchor.section_path == ("Level 1", "Level 2A")
        
    finally:
        Path(temp_path).unlink()


def test_format_override() -> None:
    """Test explicit format specification."""
    markdown = "# Test\n\nParagraph."
    
    # Save with .txt extension but load as markdown
    with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
        f.write(markdown)
        temp_path = f.name
    
    try:
        doc = load(temp_path, format="md")
        
        # Should parse as markdown
        assert doc.meta["format"] == "md"
        assert len(doc.blocks) == 2
        assert doc.blocks[0].type == "heading"
        assert doc.blocks[0].text == "Test"
        
    finally:
        Path(temp_path).unlink()


def test_empty_file() -> None:
    """Test loading an empty file."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
        f.write("")
        temp_path = f.name
    
    try:
        doc = load(temp_path)
        assert len(doc.blocks) == 0
        
    finally:
        Path(temp_path).unlink()


def test_file_not_found() -> None:
    """Test error handling for missing file."""
    with pytest.raises(FileNotFoundError):
        load("/nonexistent/file.txt")


def test_unsupported_format() -> None:
    """Test error handling for unsupported format."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".xyz", delete=False) as f:
        f.write("content")
        temp_path = f.name
    
    try:
        with pytest.raises(ValueError, match="Unsupported format"):
            load(temp_path)
    finally:
        Path(temp_path).unlink()


def test_block_indices() -> None:
    """Test that block_index increments correctly."""
    text = """Para 1.

Para 2.

Para 3."""
    
    with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
        f.write(text)
        temp_path = f.name
    
    try:
        doc = load(temp_path)
        
        # Verify sequential indices
        for i, block in enumerate(doc.blocks):
            assert block.anchor.block_index == i
            
    finally:
        Path(temp_path).unlink()
