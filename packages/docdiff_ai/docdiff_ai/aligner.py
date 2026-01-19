"""AI-powered block alignment (stub implementation)."""

from typing import Any, Dict, List, Optional

from docschemas import Block


def ai_align(
    blocks_a: List[Block],
    blocks_b: List[Block],
    *,
    provider: str = "openai",
    model: Optional[str] = None,
    config: Optional[Dict[str, Any]] = None
) -> List[tuple[Optional[Block], Optional[Block]]]:
    """Use AI to improve block alignment between versions.
    
    TODO: Full implementation coming soon.
    
    This will use AI (LLM embeddings or direct inference) to:
    - Find semantic matches when structural anchors differ
    - Handle content that was heavily rephrased
    - Improve matching for reordered sections
    
    Args:
        blocks_a: Blocks from first document
        blocks_b: Blocks from second document
        provider: AI provider (openai, anthropic, local, etc.)
        model: Optional model override
        config: Provider-specific configuration
        
    Returns:
        List of aligned block pairs (None indicates no match)
        
    Raises:
        NotImplementedError: This is a stub
    """
    raise NotImplementedError(
        "AI alignment is not yet implemented. "
        "This package provides the API interface for future development."
    )


def compute_semantic_similarity(block_a: Block, block_b: Block) -> float:
    """Compute semantic similarity using AI embeddings.
    
    TODO: Full implementation coming soon.
    
    Args:
        block_a: First block
        block_b: Second block
        
    Returns:
        Similarity score (0.0-1.0)
        
    Raises:
        NotImplementedError: This is a stub
    """
    raise NotImplementedError("Semantic similarity not yet implemented")
