"""AI-powered change summarization (stub implementation)."""

from __future__ import annotations

from typing import Any

from docschemas import Change, Report


def summarize_changes(
    report: Report,
    *,
    provider: str = "openai",
    model: str | None = None,
    style: str = "executive",
    config: dict[str, Any] | None = None
) -> str:
    """Generate natural language summary of changes.

    TODO: Full implementation coming soon.

    This will use AI to:
    - Generate executive summaries of document changes
    - Highlight key modifications and their impact
    - Group related changes into coherent narratives
    - Support multiple summary styles (executive, technical, detailed)

    Args:
        report: Diff report to summarize
        provider: AI provider (openai, anthropic, local, etc.)
        model: Optional model override
        style: Summary style (executive, technical, detailed, bullet)
        config: Provider-specific configuration

    Returns:
        Natural language summary

    Raises:
        NotImplementedError: This is a stub
    """
    raise NotImplementedError(
        "AI summarization is not yet implemented. "
        "This package provides the API interface for future development."
    )


def explain_change(
    change: Change,
    *,
    context: dict[str, Any] | None = None
) -> str:
    """Generate natural language explanation of a single change.

    TODO: Full implementation coming soon.

    Args:
        change: Change to explain
        context: Optional context (surrounding blocks, metadata)

    Returns:
        Natural language explanation

    Raises:
        NotImplementedError: This is a stub
    """
    raise NotImplementedError("Change explanation not yet implemented")


def detect_intent(
    changes: list[Change],
    *,
    provider: str = "openai"
) -> list[str]:
    """Detect author intent from change patterns.

    TODO: Full implementation coming soon.

    Examples:
    - "Reorganized section structure"
    - "Updated technical specifications"
    - "Fixed typos and grammar"
    - "Added new compliance requirements"

    Args:
        changes: List of changes to analyze
        provider: AI provider

    Returns:
        List of detected intents

    Raises:
        NotImplementedError: This is a stub
    """
    raise NotImplementedError("Intent detection not yet implemented")
