from __future__ import annotations

from sklearn.feature_extraction.text import TfidfVectorizer

def extract_topics(texts, top_k: int = 12):
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1,2), min_df=1)
    X = vectorizer.fit_transform(texts)
    scores = X.mean(axis=0).A1
    vocab = vectorizer.get_feature_names_out()
    ranked = sorted(zip(vocab, scores), key=lambda x: x[1], reverse=True)
    return [{"term": w, "score": float(s)} for w, s in ranked[:top_k]]
