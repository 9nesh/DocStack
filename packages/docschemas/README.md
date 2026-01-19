# docschemas

Shared Pydantic models for the DocStack document processing toolkit.

## Overview

`docschemas` provides the core data models used across all DocStack packages:

- **Document**: A structured document composed of blocks
- **Block**: A single piece of content (heading, paragraph, etc.)
- **Anchor**: Stable identifier for a block enabling reliable diff tracking
- **Change**: Representation of a change between versions (stub)
- **Report**: Collection of changes between documents (stub)

## Installation

```bash
pip install docschemas
```

## Usage

```python
from docschemas import Document, Block, Anchor

# Create a simple document
doc = Document(
    source="example.txt",
    blocks=[
        Block(
            type="heading",
            text="Introduction",
            anchor=Anchor(kind="heading", block_index=0, block_id="abc123")
        ),
        Block(
            type="paragraph",
            text="This is the first paragraph.",
            anchor=Anchor(kind="paragraph", block_index=1, block_id="def456")
        )
    ]
)

# Serialize to JSON-compatible dict
data = doc.to_dict()

# Deserialize back
doc2 = Document.from_dict(data)
```

## Schema Version

Current schema version: `0.1.0`

All models include `schema_version` fields to support forward compatibility as the format evolves.

## License

MIT
