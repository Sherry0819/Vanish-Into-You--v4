from __future__ import annotations

import re
import statistics
from collections import Counter
from typing import Dict, List

TOKEN_RE = re.compile(r"[A-Za-z']+")
SENT_SPLIT = re.compile(r"[.!?]+")

STOPWORDS = set([
    "the","a","an","and","or","but","if","then","so","to","of","in","on","for","with","as","at","by",
    "is","are","was","were","be","been","being","it","this","that","these","those","i","you","we","they",
    "my","your","our","their","me","him","her","them","us","from","about","into","over","under","not"
])

def _sentences(text: str) -> List[str]:
    parts = [p.strip() for p in SENT_SPLIT.split(text) if p.strip()]
    return parts

def _tokens(text: str) -> List[str]:
    return [t.lower() for t in TOKEN_RE.findall(text or "")]

def extract_style_features(texts: List[str]) -> Dict:
    sentence_lengths = []
    exclamations = 0
    questions = 0
    pronoun_counts = Counter()
    all_tokens = []

    for t in texts:
        t = str(t)
        exclamations += t.count("!")
        questions += t.count("?")

        for s in _sentences(t):
            toks = _tokens(s)
            if toks:
                sentence_lengths.append(len(toks))
                all_tokens.extend(toks)

        # pronouns
        for p in ["i","you","we","they"]:
            pronoun_counts[p] += len(re.findall(rf"\\b{p}\\b", t.lower()))

    avg_len = statistics.mean(sentence_lengths) if sentence_lengths else 0.0
    std_len = statistics.pstdev(sentence_lengths) if len(sentence_lengths) > 1 else 0.0

    # frequent phrases (bigrams/trigrams) for style writer
    content_tokens = [t for t in all_tokens if t not in STOPWORDS and len(t) > 2]
    bigrams = list(zip(content_tokens, content_tokens[1:]))
    trigrams = list(zip(content_tokens, content_tokens[1:], content_tokens[2:]))
    top_bi = [" ".join(bg) for bg, _ in Counter(bigrams).most_common(15)]
    top_tri = [" ".join(tg) for tg, _ in Counter(trigrams).most_common(10)]

    return {
        "avg_sentence_length": float(round(avg_len, 2)),
        "sentence_length_std": float(round(std_len, 2)),
        "exclamation_count": int(exclamations),
        "question_count": int(questions),
        "pronouns": dict(pronoun_counts),
        "top_phrases": {
            "bigrams": top_bi,
            "trigrams": top_tri
        }
    }
