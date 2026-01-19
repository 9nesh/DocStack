# DocStack

> **Library-first toolkit for document change intelligence**

[![CI](https://github.com/9nesh/DocStack/actions/workflows/ci.yml/badge.svg)](https://github.com/9nesh/DocStack/actions)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

DocStack is a **production-quality monorepo** containing multiple publishable Python packages for document parsing, diff, and change intelligence. Everything is **local-first**, **deterministic**, and **general-purpose**.

## 📦 Packages

| Package | Version | Status | Description |
|---------|---------|--------|-------------|
| **docschemas** | 0.1.0 | ✅ Stable | Shared Pydantic models for document structure |
| **docanchors** | 0.1.0 | ✅ Stable | Parse documents into structured blocks with stable anchors |
| **docdiff** | 0.1.0 | 🚧 Planned | Structure-aware diff engine |
| **docdiff_ai** | 0.1.0 | 🚧 Planned | Optional AI augmentations for diff |

## 🚀 Quick Start

### Install

```bash
# Install the stable parser
pip install docanchors

# Or install from source
pip install -e packages/docanchors
```

### Use

```python
from docanchors import load

# Load any supported format (PDF/DOCX/MD/TXT)
doc = load("report.pdf")

# Access structured blocks
for block in doc.blocks:
    print(f"{block.type}: {block.text[:50]}...")
    print(f"  ID: {block.anchor.block_id}")
    print(f"  Page: {block.anchor.page}")
    print(f"  Section: {' > '.join(block.anchor.section_path)}")
```

## 🎯 What Makes DocStack Different

### 1. Stable Anchors
Every content block gets a **deterministic anchor** that survives document changes:
- `block_id`: SHA1 hash of kind + page + section + normalized text
- `section_path`: Hierarchical location (e.g., `["Chapter 1", "Section 1.1"]`)
- `page`: Page number (for PDFs)
- `block_index`: Sequential position

### 2. Deterministic Output
Same input → **identical output** every time. No randomness, no external services, no surprises.

### 3. General Purpose
No assumptions about your use case. Perfect for:
- Document diff engines
- Change tracking systems
- Compliance and audit tools
- RAG systems needing stable references
- Version control for documents

### 4. Local First
Zero network calls. Zero external dependencies. Your documents stay on your machine.

## 📚 Supported Formats

| Format | Extension | Features |
|--------|-----------|----------|
| **PDF** | `.pdf` | Page-aware paragraph extraction |
| **Word** | `.docx` | Heading detection, section paths, style preservation |
| **Markdown** | `.md` | Full heading hierarchy, section paths |
| **Plain Text** | `.txt` | Paragraph splitting |

## 🏗️ Architecture

```
docstack/
├── packages/
│   ├── docschemas/     # Shared Pydantic models
│   ├── docanchors/     # Document parsing (✅ IMPLEMENTED)
│   ├── docdiff/        # Diff engine (🚧 SCAFFOLD)
│   └── docdiff_ai/     # AI augmentations (🚧 SCAFFOLD)
├── examples/           # Usage examples
└── .github/workflows/  # CI/CD
```

### Package Dependencies

```
docschemas (base models)
    ↓
docanchors (parsing)
    ↓
docdiff (diff engine)
    ↓
docdiff_ai (optional AI)
```

Each package is **independently publishable** to PyPI with its own `pyproject.toml`.

## 🧪 Examples

### Parse and Dump Structure

```bash
python examples/01_anchor_dump.py report.pdf
python examples/01_anchor_dump.py document.md --json > doc.json
```

### Compare Documents (planned)

```bash
python examples/02_diff_stub.py doc_v1.pdf doc_v2.pdf
```

## 🛠️ Development

### Install for Development

```bash
# Clone the repo
git clone https://github.com/9nesh/DocStack.git
cd DocStack

# Install all packages in editable mode
pip install -e packages/docschemas
pip install -e packages/docanchors
pip install -e packages/docdiff
pip install -e packages/docdiff_ai

# Install dev dependencies
pip install pytest pytest-cov ruff mypy
```

### Run Tests

```bash
# Test all packages
pytest packages/docschemas/tests/ -v
pytest packages/docanchors/tests/ -v

# With coverage
pytest packages/docanchors/tests/ --cov=docanchors --cov-report=html
```

### Lint and Type Check

```bash
# Lint
ruff check packages/

# Type check
mypy packages/docanchors/docanchors/
```

## 📖 Documentation

Each package has its own detailed README:

- [docschemas](packages/docschemas/README.md) - Core data models
- [docanchors](packages/docanchors/README.md) - Document parsing with stable anchors
- [docdiff](packages/docdiff/README.md) - Diff engine (planned)
- [docdiff_ai](packages/docdiff_ai/README.md) - AI augmentations (planned)

## 🗺️ Roadmap

### ✅ Phase 1: Foundation (Current)
- [x] Monorepo structure
- [x] `docschemas`: Core models
- [x] `docanchors`: Full implementation (PDF/DOCX/MD/TXT)
- [x] Tests (determinism, roundtrip)
- [x] CI/CD pipeline
- [x] Documentation

### 🚧 Phase 2: Diff Engine (Next)
- [ ] Implement block matching using anchors
- [ ] Move detection
- [ ] Similarity scoring
- [ ] Change classification (add/delete/modify/move)
- [ ] Report generation

### 🔮 Phase 3: AI Augmentation (Future)
- [ ] Semantic similarity using embeddings
- [ ] AI-powered block alignment
- [ ] Natural language change summaries
- [ ] Intent detection
- [ ] Multi-provider support (OpenAI, Anthropic, local)

## 🤝 Contributing

Contributions welcome! Areas where you can help:

1. **Diff engine implementation** - See TODOs in `packages/docdiff/`
2. **Additional format support** - HTML, RTF, etc.
3. **Better PDF parsing** - Table detection, image extraction
4. **Performance optimizations** - Large document handling
5. **Documentation** - More examples, tutorials

## 📄 License

MIT License - see [LICENSE](LICENSE) for details.

## 🔗 Links

- **GitHub**: https://github.com/9nesh/DocStack
- **Issues**: https://github.com/9nesh/DocStack/issues
- **Author**: Inesh Tickoo

---

**Built with 💙 for reliable document change tracking**
