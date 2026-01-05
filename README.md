
Medical research assistant is a Python-based project that implements a Retrieval Augmented Generation (RAG) pipeline. It's designed to process documents, build a knowledge graph, and utilize this graph along with vector search and reranking to answer queries based on the ingested information.

## Features

- **Comprehensive Document Processing:** Ingests documents from various sources with focus on medical literature (PubMed Central). Supports Raw PMC JSON and Pre-chunked JSON formats with batch processing for large datasets.
- **Knowledge Graph Construction:** Builds dynamic knowledge graphs representing entities, concepts, and relationships.
- **Advanced Retrieval System:** FAISS vector store integration with reranking (Jina AI, FlashRank) for improved relevance.
- **Pre-built FAISS Index:** Includes a pre-built FAISS index (`faiss_index/`) for immediate use, based on the default dataset (`data/output/processed_pmc_data/pmc_chunks.json`), saving setup time.
- **Retrieval Augmented Generation:** Combines vector search and knowledge graph traversal with LLMs for comprehensive answers.
- **Interactive Streamlit Application:** User-friendly interface with dynamic API key input, pipeline control, real-time graph traversal visualization, conversation history, and quick query suggestions.
- **Semantic Caching:** LLM response caching with configurable similarity thresholds using Langchain's SQLite and FAISS-backed cache.
- **Modular Design:** Highly configurable via environment variables and extensible framework for knowledge discovery.


## Installation

1. **Clone and setup:**

    ```bash
    cd medical_graph_rag
    python3 -m venv venv  # Python 3.11+ required
    source venv/bin/activate  # Windows: venv\Scripts\activate
    ```

2. **Install dependencies:**

    **Using uv (Recommended):**
    ```bash
    pip install uv
    uv sync --all-extras
    ```

    **Using pip:**
    ```bash
    pip install -e ".[dev,test]"
    ```

3. **Environment setup:**
    Create a `.env` file in the root directory. See `.env.example` for required variables.

## Usage

**Quick Start:**

1. Run the Streamlit application: `streamlit run app.py`
2. Enter your API key in the sidebar (if not set in `.env`)
3. Click "Initialize Pipeline" - the pre-built FAISS index allows immediate querying
4. Start asking questions or load custom documents

**Application Interface:**

- **Sidebar (`:dna: Medical RAG Config`):** API configuration, pipeline control, settings, and document loading
- **Main Interface:** Query input with real-time graph visualization, LLM answers, and conversation history

## Configuration

Configuration is managed through environment variables (`.env` file) and defaults in `src/medical_graph_rag/core/config.py`.

**Priority order:**
1. Streamlit UI settings (session-specific)
2. Environment variables
3. Config defaults

Key settings include model names (`LLM_MODEL_NAME`, `EMBEDDING_MODEL_NAME`), paths, and processing parameters.

## Project Structure

```text
.
├── .env.example
├── .github/
├── .gitignore
├── LICENSE
├── README.md
├── app.py
├── data/
│   ├── input/
│   └── output/
├── faiss_index/
├── pyproject.toml
├── pytest.ini
├── src/
│   └── medical_graph_rag/
│       ├── core/
│       ├── data_processing/
│       ├── knowledge_graph/
│       └── nlp/
├── streaming.py
├── tests/
└── uv.lock
```

## License

This project is licensed under the MIT License - see the `LICENSE` file for details.
