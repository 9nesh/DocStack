"""Core diff engine (stub implementation)."""

from typing import Any, Dict, Optional

from docschemas import Document, Report


def diff(
    a: Document,
    b: Document,
    *,
    threshold: float = 0.8,
    options: Optional[Dict[str, Any]] = None
) -> Report:
    """Compute structure-aware diff between two documents.
    
    TODO: Full implementation coming soon.
    
    This will implement:
    - Block matching using stable anchors
    - Move detection (content that relocated)
    - Similarity scoring for modified blocks
    - Hierarchical change grouping
    
    Args:
        a: First document (typically the "before" version)
        b: Second document (typically the "after" version)
        threshold: Similarity threshold for matching modified blocks (0.0-1.0)
        options: Additional diff configuration
        
    Returns:
        Report containing detected changes
        
    Raises:
        NotImplementedError: This is a stub
    """
    raise NotImplementedError(
        "docdiff is not yet implemented. "
        "This package provides the API interface for future development."
    )


# TODO: Implement the following functions
# - _match_blocks(a: Document, b: Document) -> List[BlockMatch]
# - _detect_moves(matches: List[BlockMatch]) -> List[Move]
# - _compute_similarity(block_a: Block, block_b: Block) -> float
# - _group_changes(changes: List[Change]) -> List[ChangeGroup]
