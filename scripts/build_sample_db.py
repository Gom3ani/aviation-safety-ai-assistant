"""Build a small demo Chroma database from data/sample/sample_passages.jsonl.

It is written to its own folder, so the full knowledge base is never touched.
"""
from __future__ import annotations
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src import config
from src.embeddings import embed_texts

SAMPLE_FILE = ROOT / "data" / "sample" / "sample_passages.jsonl"
SAMPLE_DB = ROOT / "data" / "processed" / "sample_rag"
SAMPLE_COLLECTION = "aviation_safety_sample"


def build(db_path: Path = SAMPLE_DB) -> int:
    import chromadb

    lines = SAMPLE_FILE.read_text(encoding="utf-8").splitlines()
    rows = [json.loads(line) for line in lines if line.strip()]
    vectors = embed_texts([row["text"] for row in rows], config.EMBEDDING_MODEL)
    db_path.mkdir(parents=True, exist_ok=True)
    client = chromadb.PersistentClient(path=str(db_path))
    collection = client.get_or_create_collection(SAMPLE_COLLECTION)
    collection.upsert(
        ids=[row["id"] for row in rows],
        documents=[row["text"] for row in rows],
        embeddings=vectors.tolist(),
        metadatas=[
            {
                "filename": SAMPLE_FILE.name,
                "category": "Sample",
                "document_type": f"Demo passage: {row['title']}",
                "language": row["language"],
                "source_id": row["id"],
                "chunk_index": index,
            }
            for index, row in enumerate(rows)
        ],
    )
    return collection.count()


if __name__ == "__main__":
    print(f"Sample database ready: {build()} passages in {SAMPLE_DB}")
    print("Set these in .env to use it:")
    print("  CHROMA_PATH=./data/processed/sample_rag")
    print(f"  COLLECTION_NAME={SAMPLE_COLLECTION}")
