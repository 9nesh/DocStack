# Sample Document

This is a sample Markdown document for testing docanchors.

## Introduction

DocStack is a library-first toolkit for document change intelligence. It provides:

- Stable anchors for document blocks
- Deterministic parsing
- Support for multiple formats

## Features

### Parsing

The `docanchors` package can parse:

1. PDF documents
2. Microsoft Word (DOCX) files
3. Markdown files
4. Plain text files

### Anchoring

Each block gets a stable anchor with:

- Block ID (deterministic hash)
- Section path (hierarchical location)
- Page number (for PDFs)
- Block index (sequential position)

## Getting Started

Install the package:

```bash
pip install docanchors
```

Then load a document:

```python
from docanchors import load

doc = load("document.pdf")
print(f"Found {len(doc.blocks)} blocks")
```

## Conclusion

DocStack makes document change tracking reliable and deterministic.
