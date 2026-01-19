# docdiff

Structure-aware document diff engine for DocStack.

## Status

🚧 **Coming Soon** - This package provides the API scaffold for future development.

## Planned Features

- **Anchor-based matching**: Use stable block IDs from `docanchors` for reliable matching
- **Move detection**: Identify content that relocated between versions
- **Similarity scoring**: Detect modifications with configurable thresholds
- **Hierarchical grouping**: Group related changes by section
- **Multiple output formats**: Text, JSON, HTML, Markdown

## Planned API

```python
from docanchors import load
from docdiff import diff

# Load two versions
v1 = load("report_v1.pdf")
v2 = load("report_v2.pdf")

# Compute diff
report = diff(v1, v2)

# Access changes
for change in report.changes:
    print(f"{change.type}: {change.block_id}")
```

## Architecture Plans

The diff engine will implement:

1. **Block matching**: Match blocks across versions using stable `block_id`s
2. **Move detection**: Detect blocks that moved (same ID, different position)
3. **Content comparison**: Compare similar blocks to detect modifications
4. **Change classification**: Categorize as add/delete/modify/move
5. **Hierarchical grouping**: Group changes by section for better reporting

## Contributing

Interested in implementing the diff engine? See the TODOs in `diff.py` for starting points.

## License

MIT
