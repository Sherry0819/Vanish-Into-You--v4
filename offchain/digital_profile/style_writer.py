from __future__ import annotations

import argparse
import json
import random
import re
from pathlib import Path

from safety_rules import is_safe

SENT_SPLIT = re.compile(r"(?<=[.!?])\s+")

def _split_sentences(text: str):
    text = (text or "").strip()
    if not text:
        return []
    return re.split(SENT_SPLIT, text)

def _adjust_punctuation(s: str, question_bias: float, exclaim_bias: float) -> str:
    s = s.strip()
    if not s:
        return s
    # If sentence already ends with punctuation, keep it.
    if s[-1] in ".!?":
        return s
    r = random.random()
    if r < question_bias:
        return s + "?"
    if r < question_bias + exclaim_bias:
        return s + "!"
    return s + "."

def _inject_phrase(s: str, phrases: list[str]) -> str:
    if not phrases:
        return s
    # 35% chance to inject a signature phrase as a clause
    if random.random() > 0.35:
        return s
    phrase = random.choice(phrases)
    # simple injection: add as a trailing clause
    if len(s) < 40:
        return f"{s}, {phrase}"
    return f"{s} — {phrase}"

def rewrite_in_style(text: str, profile: dict, seed: int = 7) -> str:
    random.seed(seed)
    if not is_safe(text):
        return "[Blocked] The requested content may contain sensitive credential-related instructions."

    style = profile.get("style", {})
    q = float(style.get("question_count", 0))
    e = float(style.get("exclamation_count", 0))
    total = max(q + e + 20.0, 1.0)
    question_bias = min(0.25, q / total)
    exclaim_bias = min(0.20, e / total)

    phrases = []
    ph = style.get("top_phrases", {})
    phrases += ph.get("trigrams", [])[:8]
    phrases += ph.get("bigrams", [])[:10]

    sents = _split_sentences(text)
    out = []
    for s in sents:
        s2 = _inject_phrase(s.strip(), phrases)
        s3 = _adjust_punctuation(s2, question_bias=question_bias, exclaim_bias=exclaim_bias)
        out.append(s3)

    # light “voice” wrapper
    header = "I’ll say it this way:"
    return header + "\n" + " ".join(out)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--profile", required=True, help="Path to persona_profile.json")
    ap.add_argument("--text", required=True, help="Input text to rewrite")
    ap.add_argument("--seed", type=int, default=7)
    args = ap.parse_args()

    prof = json.loads(Path(args.profile).read_text(encoding="utf-8"))
    print(rewrite_in_style(args.text, prof, seed=args.seed))

if __name__ == "__main__":
    main()
