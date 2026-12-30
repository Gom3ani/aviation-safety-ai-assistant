# Aviation Safety AI Assistant

A Retrieval-Augmented Generation (RAG) assistant for aviation safety and Safety Management Systems (SMS).

## Project structure

- `api/` — FastAPI backend and query endpoints
- `frontend/` — Streamlit user interface
- `src/` — embeddings, retrieval, RAG pipeline, and answer generation
- `data/evaluation/` — evaluation questions
- `data/sample/` — small demo passages for trying the project
- `data/processed/knowledge_rag/` — local vector-store data (not committed)
- `docs/` — architecture documentation
- `notebooks/` — development and RAG pipeline notebook
- `scripts/` — run utilities
- `tests/` — API tests

## Requirements

- Python 3.10+
- Ollama installed locally
- An Ollama model (default: `qwen2.5:1.5b`)
- The local Chroma knowledge base, generated or supplied separately

## Setup

1. Create and activate a virtual environment.
2. Install dependencies: `pip install -r requirements.txt`.
3. Copy `.env.example` to `.env` and adjust settings if needed.
4. Start Ollama and pull the configured model.
5. Ensure the Chroma knowledge base is available at the configured path.
6. Start the API and Streamlit frontend using the provided run scripts or the instructions in `README_AR.md`.

## Try it with the sample data

The full knowledge base is not in this repository. To try the project without it:

1. Complete setup steps 1 to 4 above.
2. Run `python scripts/build_sample_db.py`. The first run downloads the `BAAI/bge-m3` embedding model.
3. In `.env`, set `CHROMA_PATH=./data/processed/sample_rag` and `COLLECTION_NAME=aviation_safety_sample`.
4. Run `python scripts/run_all.py`, then open http://localhost:8501.

The sample is ten short passages in English and Arabic, written for this demo. They are not official ICAO or FAA text.

## Documentation

See [README_AR.md](README_AR.md) for the detailed Arabic guide, run instructions, project status, database schema, and validation notes.

## Important data note

The local Chroma database and source corpus are intentionally excluded from GitHub. See `data/processed/knowledge_rag/README.txt` for the expected setup. Do not commit secrets, `.env` files, virtual environments, or private source documents.

## Disclaimer

This is an educational project. Do not use it for operational or safety-critical aviation decisions.

## License

The code and sample data are released under the [MIT License](LICENSE).
