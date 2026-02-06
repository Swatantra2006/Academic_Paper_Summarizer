# Academic Paper Summarizer API Documentation

## Overview

The Academic Paper Summarizer is a Python tool that leverages ScaleDown's context compression API to intelligently compress and summarize academic papers. It reduces token usage by up to 80% while preserving semantic meaning and key research insights.

## Features

- **Single Paper Summarization**: Compress individual academic papers into concise summaries
- **Focused Summaries**: Generate summaries emphasizing specific aspects (methodology, results, conclusions)
- **Batch Processing**: Summarize multiple papers efficiently
- **Comparative Analysis**: Compare and contrast multiple papers in a single synthesized summary
- **Token Optimization**: Automatic compression optimized for your target LLM

## Installation

### Prerequisites

```bash
pip install scaledown
```

### Setup

1. Get your ScaleDown API key from [scaledown.ai](https://scaledown.ai)
2. Set your API key:

```bash
export SCALEDOWN_API_KEY="sk-your-api-key-here"
```

Or set it in your Python code:

```python
import os
os.environ['SCALEDOWN_API_KEY'] = 'sk-your-api-key-here'
```

## Quick Start

```python
from academic_paper_summarizer import AcademicPaperSummarizer

# Initialize the summarizer
summarizer = AcademicPaperSummarizer()

# Load and summarize a paper
paper_text = summarizer.load_paper("paper.pdf")
result = summarizer.summarize_paper(paper_text)

print(result['summary'])
print(f"Token reduction: {result['reduction_ratio']:.1f}%")
```

## API Reference

### Class: `AcademicPaperSummarizer`

Main class for academic paper compression and summarization.

#### Constructor

```python
AcademicPaperSummarizer(compression_rate="auto", target_model="gpt-4o")
```

**Parameters:**
- `compression_rate` (str, optional): Target compression rate. Default: `"auto"`
  - Options: `"auto"`, `0.1` to `0.9` (float for specific ratio)
- `target_model` (str, optional): Target LLM model for optimization. Default: `"gpt-4o"`
  - Options: `"gpt-4o"`, `"gpt-4"`, `"claude-3-opus"`, etc.

**Returns:** `AcademicPaperSummarizer` instance

**Example:**
```python
# Auto compression optimized for GPT-4
summarizer = AcademicPaperSummarizer()

# 50% compression rate for Claude
summarizer = AcademicPaperSummarizer(
    compression_rate=0.5,
    target_model="claude-3-opus"
)
```

---

### Method: `load_paper()`

Load an academic paper from a file.

```python
load_paper(file_path)
```

**Parameters:**
- `file_path` (str or Path): Path to the paper file (supports .txt, .md, and other text formats)

**Returns:** `str` - Paper content as text

**Raises:**
- `FileNotFoundError`: If the file doesn't exist

**Example:**
```python
paper_text = summarizer.load_paper("research/my_paper.txt")
```

---

### Method: `summarize_paper()`

Compress and summarize an academic paper.

```python
summarize_paper(paper_text, focus_area=None)
```

**Parameters:**
- `paper_text` (str): Full text of the academic paper
- `focus_area` (str, optional): Specific aspect to emphasize. Default: `None`
  - Options: `"methodology"`, `"results"`, `"conclusions"`, `"background"`, `"limitations"`, or any custom focus

**Returns:** `dict` with the following keys:
- `summary` (str): Compressed summary text
- `original_tokens` (int): Token count before compression
- `compressed_tokens` (int): Token count after compression
- `reduction_ratio` (float): Percentage of tokens saved

**Example:**
```python
# General summary
result = summarizer.summarize_paper(paper_text)

# Methodology-focused summary
result = summarizer.summarize_paper(
    paper_text, 
    focus_area="methodology"
)

print(f"Summary: {result['summary']}")
print(f"Saved {result['reduction_ratio']:.1f}% tokens")
```

---

### Method: `batch_summarize()`

Summarize multiple papers at once.

```python
batch_summarize(paper_paths, focus_area=None)
```

**Parameters:**
- `paper_paths` (list[str]): List of file paths to academic papers
- `focus_area` (str, optional): Optional focus area applied to all papers

**Returns:** `list[dict]` - List of summary results, each containing:
- `file` (str): Path to the paper
- `summary` (dict): Summary result (same structure as `summarize_paper()`)
- `error` (str, optional): Error message if summarization failed

**Example:**
```python
papers = [
    "papers/paper1.txt",
    "papers/paper2.txt",
    "papers/paper3.txt"
]

results = summarizer.batch_summarize(papers, focus_area="results")

for item in results:
    print(f"\n{item['file']}:")
    if 'error' not in item:
        print(item['summary']['summary'])
    else:
        print(f"Error: {item['error']}")
```

---

### Method: `generate_comparative_summary()`

Generate a comparative analysis of multiple papers.

```python
generate_comparative_summary(papers_dict)
```

**Parameters:**
- `papers_dict` (dict): Dictionary mapping paper names to their full text
  - Format: `{"Paper Title": "paper text", ...}`

**Returns:** `dict` with the following keys:
- `comparative_summary` (str): Synthesized comparative analysis
- `papers_analyzed` (int): Number of papers compared
- `original_tokens` (int): Combined token count before compression
- `compressed_tokens` (int): Token count after compression
- `reduction_ratio` (float): Percentage of tokens saved

**Example:**
```python
papers = {
    "Neural Networks for NLP": paper1_text,
    "Transformer Architecture": paper2_text,
    "BERT and Beyond": paper3_text
}

comparison = summarizer.generate_comparative_summary(papers)

print(comparison['comparative_summary'])
print(f"\nAnalyzed {comparison['papers_analyzed']} papers")
print(f"Token reduction: {comparison['reduction_ratio']:.1f}%")
```

## Usage Examples

### Example 1: Basic Paper Summary

```python
from academic_paper_summarizer import AcademicPaperSummarizer

# Initialize
summarizer = AcademicPaperSummarizer()

# Load paper
paper = summarizer.load_paper("quantum_computing.txt")

# Generate summary
result = summarizer.summarize_paper(paper)

print("Summary:", result['summary'])
print(f"Compression: {result['original_tokens']} → {result['compressed_tokens']} tokens")
print(f"Saved: {result['reduction_ratio']:.1f}%")
```

### Example 2: Literature Review with Multiple Papers

```python
# Process multiple papers for a literature review
papers = [
    "papers/smith2024.txt",
    "papers/jones2023.txt",
    "papers/chen2024.txt"
]

# Batch summarize with focus on methodology
results = summarizer.batch_summarize(papers, focus_area="methodology")

# Print methodologies
for item in results:
    paper_name = item['file'].split('/')[-1]
    print(f"\n{paper_name}:")
    print(item['summary']['summary'])
```

### Example 3: Comparative Analysis

```python
# Compare different approaches in machine learning papers
papers = {
    "CNN Approach": cnn_paper_text,
    "RNN Approach": rnn_paper_text,
    "Transformer Approach": transformer_paper_text
}

comparison = summarizer.generate_comparative_summary(papers)

print("Comparative Analysis:")
print(comparison['comparative_summary'])
```

### Example 4: Custom Compression Settings

```python
# High compression for quick overview (70% reduction)
quick_summarizer = AcademicPaperSummarizer(
    compression_rate=0.3,  # Keep only 30% of tokens
    target_model="gpt-4o"
)

# Lower compression for detailed analysis (40% reduction)
detailed_summarizer = AcademicPaperSummarizer(
    compression_rate=0.6,  # Keep 60% of tokens
    target_model="gpt-4o"
)

quick_result = quick_summarizer.summarize_paper(paper_text)
detailed_result = detailed_summarizer.summarize_paper(paper_text)
```

## Focus Areas

You can customize summaries by specifying a `focus_area` parameter:

| Focus Area | Description |
|------------|-------------|
| `"methodology"` | Emphasizes research methods, experimental design, data collection |
| `"results"` | Highlights findings, statistical outcomes, key discoveries |
| `"conclusions"` | Focuses on implications, future work, limitations |
| `"background"` | Emphasizes literature review, theoretical framework |
| `"limitations"` | Highlights study constraints and potential biases |
| `"applications"` | Focuses on practical implications and use cases |
| Custom string | Provide any specific aspect you want to emphasize |

## Best Practices

1. **File Formats**: Use plain text formats (.txt, .md) for best results. For PDFs, convert to text first using tools like `pdftotext` or `PyPDF2`.

2. **Preprocessing**: Clean your papers before summarization:
   - Remove headers/footers
   - Clean up references if not needed
   - Keep abstract and conclusions

3. **Token Budget**: Consider your target LLM's context window:
   - GPT-4 Turbo: 128K tokens
   - Claude 3: 200K tokens
   - Adjust compression rate accordingly

4. **Batch Processing**: For large literature reviews, process papers in smaller batches to avoid rate limits.

5. **Focus Areas**: Use specific focus areas to get more relevant summaries for your research needs.

## Error Handling

```python
try:
    result = summarizer.summarize_paper(paper_text)
except FileNotFoundError as e:
    print(f"Paper not found: {e}")
except Exception as e:
    print(f"Summarization failed: {e}")
```

## Performance Metrics

The summarizer provides detailed metrics for each operation:

```python
result = summarizer.summarize_paper(paper_text)

metrics = {
    'original_tokens': result['original_tokens'],
    'compressed_tokens': result['compressed_tokens'],
    'reduction_ratio': result['reduction_ratio'],
    'cost_savings': calculate_cost_savings(result)  # Your cost calculation
}
```

## Configuration

### Environment Variables

```bash
# Required
export SCALEDOWN_API_KEY="sk-your-api-key"

# Optional (uses default if not set)
export SCALEDOWN_API_URL="https://api.scaledown.xyz"
```

### Supported Models

The summarizer supports optimization for various target models:

- OpenAI: `gpt-4o`, `gpt-4-turbo`, `gpt-4`, `gpt-3.5-turbo`
- Anthropic: `claude-3-opus`, `claude-3-sonnet`, `claude-3-haiku`
- Google: `gemini-pro`
- Others: Any model with a known tokenizer

## Troubleshooting

### Common Issues

**API Key Error**
```
Error: SCALEDOWN_API_KEY not found
```
Solution: Set your API key in environment variables or code.

**High Token Count**
```
Warning: Compressed tokens still exceed model limit
```
Solution: Increase compression rate or pre-process the paper to remove unnecessary sections.

**Rate Limiting**
```
Error: Rate limit exceeded
```
Solution: Implement delays between batch operations or upgrade your ScaleDown plan.

## License

MIT License - See LICENSE file for details.

## Contributing

Contributions welcome! Please submit issues or pull requests on GitHub.

## Support

- Documentation: [ScaleDown Docs](https://docs.scaledown.ai)
- API Reference: [ScaleDown API](https://api.scaledown.xyz/docs)
- Issues: Report bugs via GitHub Issues

## Changelog

### Version 1.0.0
- Initial release
- Single paper summarization
- Batch processing
- Comparative analysis
- Focus area customization
