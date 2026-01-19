#!/usr/bin/env python3
"""Example: Load a document and dump its structured blocks with anchors.

This example demonstrates the basic docanchors API:
- Load a document (PDF/DOCX/MD/TXT)
- Inspect the structured blocks
- View stable anchors
- Export to JSON

Usage:
    python 01_anchor_dump.py path/to/document.pdf
    python 01_anchor_dump.py path/to/document.md --json
"""

import argparse
import json
import sys
from pathlib import Path

# Add packages to path for development
sys.path.insert(0, str(Path(__file__).parent.parent / "packages" / "docschemas"))
sys.path.insert(0, str(Path(__file__).parent.parent / "packages" / "docanchors"))

from docanchors import load


def main() -> None:
    parser = argparse.ArgumentParser(description="Load and dump document structure")
    parser.add_argument("path", help="Path to document file")
    parser.add_argument("--json", action="store_true", help="Output full JSON")
    parser.add_argument("--limit", type=int, help="Limit number of blocks to show")
    args = parser.parse_args()
    
    # Check file exists
    if not Path(args.path).exists():
        print(f"Error: File not found: {args.path}", file=sys.stderr)
        sys.exit(1)
    
    # Load document
    print(f"Loading: {args.path}", file=sys.stderr)
    try:
        doc = load(args.path)
    except Exception as e:
        print(f"Error loading document: {e}", file=sys.stderr)
        sys.exit(1)
    
    print(f"Format: {doc.meta.get('format', 'unknown')}", file=sys.stderr)
    print(f"Blocks: {len(doc.blocks)}", file=sys.stderr)
    print(file=sys.stderr)
    
    if args.json:
        # Output full JSON
        data = doc.to_dict()
        print(json.dumps(data, indent=2))
    else:
        # Human-readable output
        blocks_to_show = doc.blocks[:args.limit] if args.limit else doc.blocks
        
        for i, block in enumerate(blocks_to_show):
            print(f"{'='*80}")
            print(f"Block {i}: {block.type}")
            print(f"{'='*80}")
            print(f"Text: {block.text[:200]}{'...' if len(block.text) > 200 else ''}")
            print()
            print(f"Anchor:")
            print(f"  block_id: {block.anchor.block_id}")
            print(f"  block_index: {block.anchor.block_index}")
            print(f"  kind: {block.anchor.kind}")
            print(f"  page: {block.anchor.page}")
            print(f"  section_path: {' > '.join(block.anchor.section_path) if block.anchor.section_path else '(root)'}")
            
            if block.meta:
                print(f"Meta: {block.meta}")
            print()
        
        if args.limit and len(doc.blocks) > args.limit:
            print(f"... and {len(doc.blocks) - args.limit} more blocks")


if __name__ == "__main__":
    main()
