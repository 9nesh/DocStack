# docdiff-ai

Optional AI augmentations for document diff operations.

## Status

🚧 **Coming Soon** - This package provides the API scaffold for future development.

## Philosophy

`docdiff-ai` is **optional** and **additive**. The core DocStack packages (`docanchors`, `docdiff`) work perfectly without AI. This package adds AI-powered enhancements for users who want them.

## Planned Features

### 1. Semantic Alignment
- Use LLM embeddings to match blocks when structure changes significantly
- Handle heavy rephrasing and content reorganization
- Improve matching for translated or heavily edited documents

### 2. Change Summarization
- Generate executive summaries of document changes
- Explain changes in natural language
- Detect author intent from change patterns

### 3. Provider Flexibility
- OpenAI (GPT-4, GPT-3.5)
- Anthropic (Claude)
- Azure OpenAI
- Local models (Ollama, llama.cpp)
- Custom providers

## Planned API

### Semantic Alignment

```python
from docanchors import load
from docdiff import diff
from docdiff_ai import ai_align

v1 = load("doc_v1.pdf")
v2 = load("doc_v2.pdf")

# Use AI to improve block matching
aligned = ai_align(v1.blocks, v2.blocks, provider="openai")

# Or use with diff directly
report = diff(v1, v2, use_ai_alignment=True)
```

### Change Summarization

```python
from docdiff_ai import summarize_changes

# Generate executive summary
summary = summarize_changes(
    report,
    style="executive",
    provider="anthropic"
)

print(summary)
# Output: "The document was updated with three major changes:
# 1. Section 2 was reorganized with updated technical specs
# 2. New compliance requirements were added to Section 4
# 3. Minor typo fixes throughout"
```

### Intent Detection

```python
from docdiff_ai import detect_intent

intents = detect_intent(report.changes)
# ["Updated technical specifications", "Added compliance requirements"]
```

## Design Principles

1. **Optional**: Never required; core functionality works without AI
2. **Provider-agnostic**: Support multiple AI providers
3. **Transparent**: Show what AI is doing and why
4. **Configurable**: Control costs, models, and behavior
5. **Privacy-aware**: Support local models for sensitive documents

## Why Separate Package?

- Keep core packages lightweight and deterministic
- Allow users to opt-in to AI features and dependencies
- Separate API keys and configuration concerns
- Enable different versioning/update cadence

## Coming Soon

Interested in implementing AI features? Check out the TODOs in the source files.

## License

MIT
