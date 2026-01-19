"""Test text normalization."""

from docanchors.normalize import normalize_text


def test_line_ending_normalization() -> None:
    """Test that different line endings are normalized to LF."""
    assert normalize_text("line1\r\nline2") == "line1\nline2"
    assert normalize_text("line1\rline2") == "line1\nline2"
    assert normalize_text("line1\nline2") == "line1\nline2"


def test_whitespace_compression() -> None:
    """Test horizontal whitespace compression."""
    assert normalize_text("one  two   three") == "one two three"
    assert normalize_text("one\t\ttwo") == "one two"
    assert normalize_text("one \t two") == "one two"


def test_blank_line_compression() -> None:
    """Test excessive blank line compression."""
    assert normalize_text("para1\n\n\n\npara2") == "para1\n\npara2"
    assert normalize_text("a\n\n\n\n\n\nb") == "a\n\nb"


def test_pdf_hyphenation_repair() -> None:
    """Test PDF hyphenation repair."""
    assert normalize_text("exam-\nple") == "example"
    assert normalize_text("docu-\nment") == "document"
    # Should not affect other hyphens
    assert normalize_text("well-known") == "well-known"
    assert normalize_text("test-\n") == "test-"  # Only at word boundary


def test_trim() -> None:
    """Test leading/trailing whitespace removal."""
    assert normalize_text("  text  ") == "text"
    assert normalize_text("\n\ntext\n\n") == "text"
    assert normalize_text("\t\ttext\t\t") == "text"


def test_none_input() -> None:
    """Test handling of None input."""
    assert normalize_text(None) == ""


def test_empty_string() -> None:
    """Test handling of empty string."""
    assert normalize_text("") == ""
    assert normalize_text("   ") == ""


def test_combined_normalization() -> None:
    """Test multiple normalizations together."""
    messy = "  This  is\ta\r\ntest-\ntext  with\n\n\nexcessive\r\n  spaces.  "
    # Note: "test-\ntext" becomes "test\ntext" (hyphenation repair only works at word boundaries)
    expected = "This is a\ntesttext with\n\nexcessive\n spaces."
    assert normalize_text(messy) == expected
