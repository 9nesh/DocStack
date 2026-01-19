"""Test deterministic output from docanchors."""

import tempfile
from pathlib import Path

import pytest

from docanchors import load


def test_txt_determinism() -> None:
    """Test that loading the same TXT file twice produces identical output."""
    text = """This is the first paragraph.

This is the second paragraph.

This is the third paragraph."""
    
    with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
        f.write(text)
        temp_path = f.name
    
    try:
        # Load twice
        doc1 = load(temp_path)
        doc2 = load(temp_path)
        
        # Serialize to dicts
        data1 = doc1.to_dict()
        data2 = doc2.to_dict()
        
        # Should be identical
        assert data1 == data2
        
        # Verify block IDs are the same
        assert len(doc1.blocks) == 3
        for i in range(3):
            assert doc1.blocks[i].anchor.block_id == doc2.blocks[i].anchor.block_id
            
    finally:
        Path(temp_path).unlink()


def test_md_determinism() -> None:
    """Test that loading the same Markdown file twice produces identical output."""
    markdown = """# Introduction

This is an introductory paragraph.

## Section 1

This is a paragraph in section 1.

## Section 2

This is a paragraph in section 2."""
    
    with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False) as f:
        f.write(markdown)
        temp_path = f.name
    
    try:
        doc1 = load(temp_path)
        doc2 = load(temp_path)
        
        data1 = doc1.to_dict()
        data2 = doc2.to_dict()
        
        assert data1 == data2
        
        # Verify structure
        assert len(doc1.blocks) == 5  # 3 headings + 2 paragraphs
        assert doc1.blocks[0].type == "heading"
        assert doc1.blocks[0].text == "Introduction"
        
    finally:
        Path(temp_path).unlink()


def test_block_id_stability() -> None:
    """Test that block IDs remain stable for identical content."""
    text1 = "This is a test paragraph."
    text2 = "This is a test paragraph."  # Identical
    
    with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f1:
        f1.write(text1)
        path1 = f1.name
    
    with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f2:
        f2.write(text2)
        path2 = f2.name
    
    try:
        doc1 = load(path1)
        doc2 = load(path2)
        
        # Same content should produce same block_id
        assert doc1.blocks[0].anchor.block_id == doc2.blocks[0].anchor.block_id
        
    finally:
        Path(path1).unlink()
        Path(path2).unlink()


def test_normalization_consistency() -> None:
    """Test that text normalization produces consistent block IDs."""
    # Different whitespace, same content
    text1 = "This  is   a    test."
    text2 = "This is a test."
    text3 = "This\tis\ta\ttest."
    
    paths = []
    for text in [text1, text2, text3]:
        with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
            f.write(text)
            paths.append(f.name)
    
    try:
        docs = [load(p) for p in paths]
        
        # All should produce the same block_id after normalization
        block_ids = [d.blocks[0].anchor.block_id for d in docs]
        assert block_ids[0] == block_ids[1] == block_ids[2]
        
    finally:
        for p in paths:
            Path(p).unlink()


def test_section_path_in_block_id() -> None:
    """Test that section_path affects block_id."""
    md1 = """# Section A

Test paragraph."""
    
    md2 = """# Section B

Test paragraph."""
    
    with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False) as f1:
        f1.write(md1)
        path1 = f1.name
    
    with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False) as f2:
        f2.write(md2)
        path2 = f2.name
    
    try:
        doc1 = load(path1)
        doc2 = load(path2)
        
        # Same paragraph text but different sections should have different IDs
        para1_id = doc1.blocks[1].anchor.block_id  # paragraph under Section A
        para2_id = doc2.blocks[1].anchor.block_id  # paragraph under Section B
        
        assert para1_id != para2_id
        
    finally:
        Path(path1).unlink()
        Path(path2).unlink()
