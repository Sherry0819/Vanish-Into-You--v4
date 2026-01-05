from __future__ import annotations

import argparse
import json
from pathlib import Path

from extract_style import extract_style_features
from topic_model import extract_topics
from generate_memorial import generate_memorial

def load_texts(path: str) -> list[str]:
    raw = Path(path).read_text(encoding="utf-8").splitlines()
    return [r.strip() for r in raw if r.strip()]

def build_profile(texts: list[str]) -> dict:
    return {
        "meta": {"n_texts": len(texts)},
        "style": extract_style_features(texts),
        "topics": extract_topics(texts),
    }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True, help="txt file with one text per line")
    ap.add_argument("--out_profile", default="reports/persona_profile.json")
    ap.add_argument("--out_portrait", default="reports/portrait.md")
    ap.add_argument("--out_phrases", default="reports/style_phrases.json")
    args = ap.parse_args()

    texts = load_texts(args.input)
    profile = build_profile(texts)

    Path(args.out_profile).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out_profile).write_text(json.dumps(profile, indent=2), encoding="utf-8")

    portrait = generate_memorial(profile)
    Path(args.out_portrait).write_text(portrait, encoding="utf-8")

    phrases = profile.get("style", {}).get("top_phrases", {})
    Path(args.out_phrases).write_text(json.dumps(phrases, indent=2), encoding="utf-8")

    print("Done:")
    print(f"- {args.out_profile}")
    print(f"- {args.out_portrait}")
    print(f"- {args.out_phrases}")

if __name__ == "__main__":
    main()
