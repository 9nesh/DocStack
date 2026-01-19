#!/usr/bin/env python3
"""Example: Demonstrate diff API (stub - not yet implemented).

This example shows the planned API for docdiff.
Currently, the diff() function raises NotImplementedError.

Usage:
    python 02_diff_stub.py doc_v1.pdf doc_v2.pdf
"""

import argparse
import sys
from pathlib import Path

# Add packages to path for development
sys.path.insert(0, str(Path(__file__).parent.parent / "packages" / "docschemas"))
sys.path.insert(0, str(Path(__file__).parent.parent / "packages" / "docanchors"))
sys.path.insert(0, str(Path(__file__).parent.parent / "packages" / "docdiff"))

from docanchors import load
from docdiff import diff


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare two document versions")
    parser.add_argument("doc_a", help="Path to first document (before)")
    parser.add_argument("doc_b", help="Path to second document (after)")
    args = parser.parse_args()
    
    # Check files exist
    for path in [args.doc_a, args.doc_b]:
        if not Path(path).exists():
            print(f"Error: File not found: {path}", file=sys.stderr)
            sys.exit(1)
    
    # Load both documents
    print(f"Loading: {args.doc_a}", file=sys.stderr)
    doc_a = load(args.doc_a)
    print(f"  Found {len(doc_a.blocks)} blocks", file=sys.stderr)
    
    print(f"Loading: {args.doc_b}", file=sys.stderr)
    doc_b = load(args.doc_b)
    print(f"  Found {len(doc_b.blocks)} blocks", file=sys.stderr)
    
    print(file=sys.stderr)
    print("Computing diff...", file=sys.stderr)
    
    try:
        # This will raise NotImplementedError
        report = diff(doc_a, doc_b)
        
        # If we get here, diff was implemented!
        print(f"Changes detected: {len(report.changes)}")
        for change in report.changes:
            print(f"  {change.type}: {change.block_id}")
            
    except NotImplementedError as e:
        print(f"\n⚠️  {e}", file=sys.stderr)
        print(file=sys.stderr)
        print("The diff functionality is not yet implemented.", file=sys.stderr)
        print("This example demonstrates the planned API.", file=sys.stderr)
        print(file=sys.stderr)
        print("When implemented, you'll be able to:", file=sys.stderr)
        print("  - Compare document versions", file=sys.stderr)
        print("  - Detect added/deleted/modified/moved blocks", file=sys.stderr)
        print("  - Generate change reports", file=sys.stderr)
        print("  - Track changes across document structure", file=sys.stderr)


if __name__ == "__main__":
    main()
