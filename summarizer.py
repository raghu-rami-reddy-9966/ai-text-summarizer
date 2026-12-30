"""Simple extractive text summarizer - no API needed.

How it works:
    1. Split text into sentences.
    2. Count word frequencies (ignoring stop words).
    3. Score each sentence by its word frequencies.
    4. Keep the top-scoring sentences in original order.

Note: The Claude API could improve this with abstractive
summaries that rewrite ideas naturally. See README.

Run:
    python summarizer.py
"""

import re
from collections import Counter

STOP_WORDS = {
    "the", "is", "a", "an", "and", "or", "of", "to", "in", "on",
    "for", "with", "as", "by", "it", "this", "that", "are", "was",
    "be", "at", "from", "has", "have", "can", "will", "their",
}

SAMPLE_TEXT = (
    "Data science is a popular field that combines statistics, programming, "
    "and domain knowledge. Python is widely used in data science because of "
    "libraries like pandas and matplotlib. Pandas helps clean and analyze "
    "data quickly. Matplotlib helps visualize data with charts and graphs. "
    "Many companies use data science to understand customers and improve "
    "business decisions. Learning data science takes practice with real "
    "datasets and small projects. Beginners should start with Python basics, "
    "then learn pandas, and then practice data visualization."
)


def summarize(text, num_sentences=3):
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    if len(sentences) <= num_sentences:
        return " ".join(sentences)

    words = re.findall(r"[a-z]+", text.lower())
    frequencies = Counter(w for w in words if w not in STOP_WORDS)

    scores = []
    for index, sentence in enumerate(sentences):
        score = sum(frequencies.get(w, 0)
                    for w in re.findall(r"[a-z]+", sentence.lower()))
        scores.append((score, index, sentence))

    top = sorted(scores, reverse=True)[:num_sentences]
    top_in_order = sorted(top, key=lambda item: item[1])
    return " ".join(sentence for _, _, sentence in top_in_order)


if __name__ == "__main__":
    print("Original text:")
    print(SAMPLE_TEXT)
    print("\nSummary:")
    print(summarize(SAMPLE_TEXT, num_sentences=3))
