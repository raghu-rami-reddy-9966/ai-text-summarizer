# AI Text Summarizer

## Goal

Summarize a paragraph of text in Python without any API, using a simple extractive method: score each sentence by word frequency and keep the most important sentences.

## Tools

- Python (standard library only: `re`, `collections`)
- Optional later: Claude API (`anthropic` SDK)

## How It Works

1. Split the text into sentences.
2. Count how often each word appears (ignoring common stop words like "the" and "is").
3. Score each sentence by adding up its word frequencies.
4. Pick the top-scoring sentences and print them in original order.

## Steps

1. Run the script: `python summarizer.py`
2. Read the summary of the built-in sample paragraph.
3. Edit `SAMPLE_TEXT` in the script with your own paragraph and run again.
4. Change `num_sentences` to make the summary longer or shorter.

## How the Claude API Can Improve This

- **Abstractive summaries:** Claude can rewrite ideas in its own words instead of only copying sentences, so summaries read naturally.
- **Understanding:** It understands context, tone, and meaning, not just word counts.
- **Control:** You can ask for bullet points, a specific length, or a simple explanation for beginners.
- Example prompt: `"Summarize this text in 3 bullet points for a beginner: <text>"`
- Keep the API key in an environment variable (`ANTHROPIC_API_KEY`), never in code.

## What I Learned

- Extractive vs abstractive summarization
- Word frequency and stop words
- Scoring and ranking sentences
- Where rule-based NLP reaches its limits, and where an LLM helps

## File

- `summarizer.py` - extractive summarizer (no API needed)
