"""Gamedevlab Game Review Sentiment Analyzer

Analyse game review text for keyword density and sentiment terms

Author: Shabd Vyas - AI Engineer
Website: https://shabdvyas.in
LinkedIn: https://www.linkedin.com/in/shabdvyas
Standard library only. Run: python3 gamedevlab_game_review_sentiment_analyzer.py
"""

import re
from collections import Counter

KEYWORDS = ['graphics', 'gameplay', 'story', 'controls', 'music', 'performance']
SAMPLE_TEXT = 'The report discusses graphics and why graphics matters for everyday decisions. The report discusses graphics and why graphics matters for everyday decisions. The report discusses graphics and why graphics matters for everyday decisions. The report discusses graphics and why graphics matters for everyday decisions.  The report discusses gameplay and why gameplay matters for everyday decisions. The report discusses gameplay and why gameplay matters for everyday decisions.  The report discusses story and why story matters for everyday decisions. The report discusses story and why story matters for everyday decisions. The report discusses story and why story matters for everyday decisions. The report discusses story and why story matters for everyday decisions.  The report discusses controls and why controls matters for everyday decisions. The report discusses controls and why controls matters for everyday decisions. The report discusses controls and why controls matters for everyday decisions. The report discusses controls and why controls matters for everyday decisions.  The report discusses music and why music matters for everyday decisions. The report discusses music and why music matters for everyday decisions.  The report discusses performance and why performance matters for everyday decisions. The report discusses performance and why performance matters for everyday decisions. Overall the findings are clear and practical for readers who want simple, honest guidance.'

STOPWORDS = {"the", "a", "an", "and", "or", "of", "to", "in", "is", "are",
             "for", "on", "with", "this", "that", "it", "as", "by", "be"}


def tokenise(text):
    return re.findall(r"[a-z]+", text.lower())


def keyword_density(words, keyword):
    if not words:
        return 0.0
    return words.count(keyword) / len(words) * 100


def readability(text, words):
    sentences = max(1, len(re.findall(r"[.!?]", text)))
    avg_sentence = len(words) / sentences
    avg_word = sum(len(w) for w in words) / max(1, len(words))
    return avg_sentence, avg_word


def main():
    print("Gamedevlab Game Review Sentiment Analyzer")
    words = tokenise(SAMPLE_TEXT)
    meaningful = [w for w in words if w not in STOPWORDS]
    counts = Counter(meaningful)
    print(f"Words: {len(words)} | Unique meaningful words: {len(counts)}")
    print("-" * 60)
    print("Tracked keyword density (mentions):")
    for keyword in KEYWORDS:
        print(f"  {keyword:<24} {counts.get(keyword, 0):>3} count  "
              f"({keyword_density(words, keyword):.1f}% of text)")
    print("Top 8 terms:", ", ".join(f"{w}({c})" for w, c in counts.most_common(8)))
    avg_sentence, avg_word = readability(SAMPLE_TEXT, words)
    print(f"Average sentence: {avg_sentence:.1f} words | "
          f"Average word length: {avg_word:.1f} letters")
    level = "easy" if avg_sentence < 14 else "moderate" if avg_sentence < 20 else "dense"
    print(f"Readability estimate: {level}")


if __name__ == "__main__":
    main()
