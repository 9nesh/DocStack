# docanchors

Parse documents into structured blocks with stable anchors. Supports PDF, DOCX, Markdown, and plain text.

## Overview

`docanchors` is a library-first document parser that produces **deterministic, structured output** from common document formats. Each content block (heading, paragraph, etc.) gets a stable anchor that enables reliable diff tracking and change detection.

**Key features:**

- **Local-first**: No network calls, no external services
- **Deterministic**: Same input → identical output every time
- **General-purpose**: Works with PDF, DOCX, Markdown, plain text
- **Stable anchors**: Content-based IDs for reliable tracking across versions

## Installation

```bash
pip install docanchors
```

## Quick Start

```python
from docanchors import load

# Load any supported format
doc = load("report.pdf")

# Access structured blocks
print(f"Found {len(doc.blocks)} blocks")

for block in doc.blocks[:3]:
    print(f"{block.type}: {block.text[:50]}...")
    print(f"  ID: {block.anchor.block_id}")
    print(f"  Page: {block.anchor.page}")
```

## Example Output

A single block as JSON:

```json
{
  "type": "paragraph",
  "text": "This document describes the architecture of our system.",
  "anchor": {
    "page": 1,
    "section_path": ["Introduction", "Overview"],
    "kind": "paragraph",
    "block_index": 3,
    "block_id": "a7f3c8e9d1b2f4a5e6c7d8e9f0a1b2c3d4e5f6a7",
    "span": null,
    "meta": {}
  },
  "meta": {
    "page": 1
  }
}
```

## Supported Formats

| Format | Extension | Features |
|--------|-----------|----------|
| PDF | `.pdf` | Page-aware paragraphs |
| Word | `.docx` | Heading detection, section paths |
| Markdown | `.md` | Heading hierarchy, section paths |
| Plain text | `.txt` | Paragraph splitting |

## How Anchors Work

Each block gets a **deterministic anchor** with:

- **`block_id`**: SHA1 hash of `kind + page + section_path + normalized_text`
- **`section_path`**: Hierarchical location (e.g., `["Chapter 1", "Section 1.1"]`)
- **`page`**: Page number (for PDFs)
- **`block_index`**: Sequential position in document

This enables:
- **Diff tracking**: Detect when content moves, changes, or is deleted
- **Change attribution**: Know exactly what changed and where
- **Version comparison**: Stable IDs across document revisions

## Advanced Usage

### Format Override

```python
# Explicit format specification
doc = load("file.txt", format="md")
```

### Serialization

```python
# Export to JSON-compatible dict
data = doc.to_dict()

# Save to file
import json
with open("doc.json", "w") as f:
    json.dump(data, f, indent=2)

# Reload from dict
from docschemas import Document
doc2 = Document.from_dict(data)
```

### Access Block Details

```python
for block in doc.blocks:
    print(f"Type: {block.type}")
    print(f"Text: {block.text}")
    print(f"Section: {' > '.join(block.anchor.section_path)}")
    print(f"Page: {block.anchor.page}")
    print(f"ID: {block.anchor.block_id}")
    print()
```

## Design Philosophy

`docanchors` is designed to be:

1. **General-purpose**: No assumptions about your use case
2. **Deterministic**: Same input always produces identical output
3. **Stable**: Anchors survive document reflow when possible
4. **Minimal**: No AI, no network, no unnecessary dependencies

Perfect for:
- Document diff engines
- Change tracking systems
- Content audit tools
- RAG systems that need stable references
- Compliance and version control

## Schema Version

Current schema: `0.1.0`

All output includes `schema_version` for forward compatibility as the format evolves.

## License

MIT

## Part of DocStack

`docanchors` is part of the **DocStack** toolkit for document change intelligence:

- **docanchors** (this package): Parse documents into structured blocks
- **docdiff**: Structure-aware diff engine
- **docdiff_ai**: Optional AI augmentations
