import hashlib

import numpy as np

from scripts import build_sample_db
from src import retriever


def word_vectors(texts, model_name):
    """Small offline stand-in for the embedding model: one bucket per word."""
    vectors = np.zeros((len(texts), 1024))
    for row, text in enumerate(texts):
        for word in text.lower().split():
            vectors[row, int(hashlib.md5(word.encode()).hexdigest(), 16) % 1024] += 1
    return vectors / np.linalg.norm(vectors, axis=1, keepdims=True)


def test_sample_database_builds_and_can_be_searched(tmp_path, monkeypatch):
    monkeypatch.setattr(build_sample_db, "embed_texts", word_vectors)
    monkeypatch.setattr(retriever, "embed_texts", word_vectors)

    assert build_sample_db.build(tmp_path) == 10
    assert build_sample_db.build(tmp_path) == 10  # running twice adds no duplicates

    search = retriever.AviationRetriever(tmp_path, build_sample_db.SAMPLE_COLLECTION)
    hits = search.search("what is a hazard and a risk", top_k=3)
    assert len(hits) == 3
    assert hits[0]["source_id"] == "sample-06"
