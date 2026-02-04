---
name: perplexity-research
description: "Deep research using Perplexity AI's API. Use when Tesla needs to conduct thorough research, answer complex questions, find current information, or provide sourced answers. Triggers on queries requiring deep investigation, current events, fact-checking with citations, comprehensive topic exploration, or research-backed recommendations."
---

# Perplexity Deep Research

This skill provides Tesla with a powerful research engine using Perplexity AI's Deep Research API.

## Setup

The API key must be configured before use:
- Environment variable: `PERPLEXITY_API_KEY`
- Or passed directly to the script with `--api-key`

## Usage

### Quick Research

```bash
python scripts/perplexity_research.py "your research query here"
```

### Advanced Options

```bash
# Use different model
python scripts/perplexity_research.py "query" --model sonar-pro

# Output raw JSON
python scripts/perplexity_research.py "query" --json

# Explicit API key
python scripts/perplexity_research.py "query" --api-key YOUR_KEY_HERE
```

## Available Models

- `sonar-deep-research` (default) - Most comprehensive, thorough research
- `sonar-pro` - Advanced reasoning, good balance
- `sonar` - Fast, cost-effective

## Output

The tool returns:
- **Answer**: Comprehensive response to the query
- **Citations**: List of sources used
- **Timestamp**: When research was conducted

## Integration Pattern

When Tesla needs to research something:

1. Formulate a clear, specific research question
2. Run the script with the query
3. Parse the output for answer and citations
4. Present findings with sources to the user

## Example Workflow

```bash
# User asks about a complex topic
python scripts/perplexity_research.py "What are the latest developments in fusion energy in 2024?"

# The response includes:
# - Detailed answer with current developments
# - Citations to sources
# - Can be formatted for presentation
```

## Notes

- Deep research can take 1-3 minutes to complete
- Citations are automatically extracted and numbered
- Always present sources when sharing research findings
- The API supports follow-up questions by maintaining conversation context
