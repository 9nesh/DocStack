# DocStack Setup & Getting Started

## ✅ What's Been Built

A complete, production-quality Python monorepo with:

### Packages Created

1. **docschemas** (v0.1.0) - ✅ Fully Implemented
   - Shared Pydantic models (Document, Block, Anchor)
   - Change and Report stubs for future use
   - Full roundtrip serialization support

2. **docanchors** (v0.1.0) - ✅ Fully Implemented
   - Document parsing for PDF, DOCX, Markdown, and Plain Text
   - Deterministic block ID generation (SHA1-based)
   - Text normalization pipeline
   - Section path tracking for hierarchical documents
   - Page-aware parsing for PDFs

3. **docdiff** (v0.1.0) - 🚧 Scaffold
   - API interface defined
   - Stubs with NotImplementedError
   - Ready for implementation

4. **docdiff_ai** (v0.1.0) - 🚧 Scaffold
   - AI augmentation interfaces defined
   - Provider system scaffolded
   - Ready for implementation

### Testing

- **docschemas**: 4 comprehensive tests (roundtrip serialization)
- **docanchors**: 20 tests covering:
  - Determinism (same input → same output)
  - All loaders (TXT, MD, DOCX, PDF)
  - Text normalization
  - Block ID stability

### Documentation

- Root README with full monorepo overview
- Individual package READMEs with:
  - Installation instructions
  - Usage examples
  - API documentation
- Examples folder with working demos

### CI/CD

- GitHub Actions workflow for Python 3.10, 3.11, 3.12
- Automated testing
- Linting with ruff and mypy

## 🚀 Quick Start

### Installation

```bash
# Clone the repo (already done)
cd /Users/ineshtickoo/Documents/projects/pack/diff

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install packages
pip install -e packages/docschemas
pip install -e packages/docanchors
pip install -e packages/docdiff
pip install -e packages/docdiff_ai

# Install dev dependencies
pip install pytest pytest-cov ruff mypy
```

### Test the Installation

```bash
# Run examples
python examples/01_anchor_dump.py examples/sample.md --limit 5
python examples/02_diff_stub.py examples/sample.md examples/sample.md

# Run tests
pytest packages/docschemas/tests/ -v
pytest packages/docanchors/tests/ -v
```

### Basic Usage

```python
from docanchors import load

# Load any document
doc = load("document.pdf")  # or .docx, .md, .txt

# Access blocks
for block in doc.blocks:
    print(f"{block.type}: {block.text[:50]}...")
    print(f"  Block ID: {block.anchor.block_id}")
    print(f"  Section: {' > '.join(block.anchor.section_path)}")

# Export to JSON
import json
with open("doc.json", "w") as f:
    json.dump(doc.to_dict(), f, indent=2)
```

## 📁 Repository Structure

```
DocStack/
├── README.md                     # Main documentation
├── LICENSE                       # MIT License
├── pyproject.toml                # Workspace configuration
├── .gitignore                    # Git ignore rules
├── .github/
│   └── workflows/
│       └── ci.yml                # CI/CD pipeline
├── packages/
│   ├── docschemas/               # Shared models
│   │   ├── docschemas/
│   │   │   ├── __init__.py
│   │   │   └── model.py
│   │   ├── tests/
│   │   ├── README.md
│   │   └── pyproject.toml
│   ├── docanchors/               # Document parsing
│   │   ├── docanchors/
│   │   │   ├── __init__.py
│   │   │   ├── api.py
│   │   │   ├── normalize.py
│   │   │   ├── anchors.py
│   │   │   └── loaders/
│   │   │       ├── pdf.py
│   │   │       ├── docx.py
│   │   │       ├── md.py
│   │   │       └── txt.py
│   │   ├── tests/
│   │   ├── README.md
│   │   └── pyproject.toml
│   ├── docdiff/                  # Diff engine (scaffold)
│   └── docdiff_ai/               # AI augmentations (scaffold)
└── examples/
    ├── 01_anchor_dump.py
    ├── 02_diff_stub.py
    └── sample.md
```

## 🎯 Key Features

### 1. Deterministic Anchoring
- Every block gets a stable `block_id` (SHA1 hash)
- Based on: kind + page + section_path + normalized_text
- Same content → same ID, always

### 2. Format Support
- **PDF**: Page-aware paragraph extraction
- **DOCX**: Heading detection, style preservation
- **Markdown**: Full heading hierarchy
- **Plain Text**: Paragraph splitting

### 3. Production Quality
- Full type hints
- Comprehensive tests
- CI/CD pipeline
- Independent package versioning
- MIT licensed

## 🔄 GitHub Integration

**Repository**: https://github.com/9nesh/DocStack

All code is pushed and ready to:
- Accept issues
- Receive pull requests
- Run CI/CD on every push
- Track changes and releases

## 🛠️ Development Workflow

### Running Tests

```bash
# All tests
pytest packages/docschemas/tests/ -v
pytest packages/docanchors/tests/ -v

# With coverage
pytest packages/docanchors/tests/ --cov=docanchors --cov-report=html
```

### Linting

```bash
# Check code
ruff check packages/

# Type checking
mypy packages/docanchors/docanchors/
```

### Publishing (Future)

Each package can be published independently:

```bash
cd packages/docanchors
python -m build
twine upload dist/*
```

## 📊 Status Summary

| Component | Status | Notes |
|-----------|--------|-------|
| Monorepo Structure | ✅ Complete | Full layout with all files |
| docschemas | ✅ Complete | Pydantic models, tests, docs |
| docanchors | ✅ Complete | Full implementation + tests |
| docdiff | 🚧 Scaffold | API defined, ready to implement |
| docdiff_ai | 🚧 Scaffold | Interfaces defined |
| Tests | ✅ Complete | 24 tests passing |
| CI/CD | ✅ Complete | GitHub Actions configured |
| Documentation | ✅ Complete | All READMEs written |
| GitHub Repo | ✅ Live | https://github.com/9nesh/DocStack |

## 🎉 What You Can Do Right Now

1. **Parse documents**:
   ```python
   from docanchors import load
   doc = load("your-file.pdf")
   ```

2. **Inspect structure**:
   ```bash
   python examples/01_anchor_dump.py your-file.md --json
   ```

3. **Start implementing diff**:
   - See TODOs in `packages/docdiff/docdiff/diff.py`
   - Use stable block IDs from docanchors
   - Implement block matching algorithm

4. **Publish packages**:
   - Test on PyPI Test
   - Publish to real PyPI
   - Install with `pip install docanchors`

## 🗺️ Next Steps

1. **Implement docdiff**:
   - Block matching using anchors
   - Move detection
   - Similarity scoring
   - Change classification

2. **Add AI features** (optional):
   - Semantic similarity with embeddings
   - Natural language summaries
   - Multi-provider support

3. **Enhance parsing**:
   - Table detection in PDFs
   - Image extraction
   - Better heading detection

4. **Performance**:
   - Streaming for large documents
   - Parallel processing
   - Caching

## 📝 Notes

- All code is type-hinted and documented
- Tests cover core functionality
- Examples demonstrate real usage
- Ready for PyPI publication
- CI will run on every push

**Repository URL**: https://github.com/9nesh/DocStack
**Author**: Inesh Tickoo
**License**: MIT
**Version**: 0.1.0
