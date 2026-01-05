from __future__ import annotations

import datetime as _dt

def generate_memorial(profile: dict) -> str:
    style = profile.get("style", {})
    topics = profile.get("topics", [])
    meta = profile.get("meta", {})

    lines = []
    lines.append("# Digital Memorial Portrait")
    lines.append("")
    lines.append(f"_Generated: {_dt.datetime.utcnow().strftime('%Y-%m-%d')} (UTC)_")
    lines.append("")
    lines.append("## Overview")
    lines.append(f"- Text samples: **{meta.get('n_texts', 'n/a')}**")
    lines.append(f"- Avg sentence length: **{style.get('avg_sentence_length', 'n/a')}** words")
    lines.append(f"- Questions vs exclamations: **{style.get('question_count', 0)}** / **{style.get('exclamation_count', 0)}**")
    lines.append("")
    lines.append("## Communication Style (interpretable signals)")
    lines.append(f"- Sentence length std: **{style.get('sentence_length_std', 'n/a')}**")
    pr = style.get("pronouns", {})
    if pr:
        lines.append(f"- Pronoun usage (I/you/we/they): **{pr.get('i',0)} / {pr.get('you',0)} / {pr.get('we',0)} / {pr.get('they',0)}**")
    lines.append("")
    lines.append("## Core Topics (TF‑IDF)")
    for t in topics:
        lines.append(f"- {t['term']} (score={t['score']:.4f})")
    lines.append("")
    lines.append("## Signature Phrases (for style)")
    ph = style.get("top_phrases", {})
    for p in (ph.get("trigrams", [])[:6] + ph.get("bigrams", [])[:6]):
        lines.append(f"- {p}")
    lines.append("")
    lines.append("> Note: This portrait is a **memorial representation** derived from authorized text traces. It does not claim to replicate consciousness.")
    return "\n".join(lines)
