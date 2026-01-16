## Semantic Quote RAG System

This repository contains my implementation of a Retrieval-Augmented Generation (RAG) system for the `Abirate/english_quotes` dataset, including data prep, model fine-tuning, a RAG pipeline, evaluation, and a Streamlit app.

### Deliverables mapping (per assignment)

- **Data prep & model fine-tuning (.py)**
  - `scripts/preprocess.py` – loads and cleans the `Abirate/english_quotes` dataset and builds a `semantic_text` field.
  - `scripts/generate_genq.py` – generates synthetic queries for quotes to create training pairs.
  - `scripts/train.py` – fine-tunes `all-MiniLM-L6-v2` on the synthetic query–quote pairs and saves the model to `models/fine-tuned-quotes/`.

- **RAG pipeline implementation**
  - `scripts/rag_pipeline.py` – loads the (fine-tuned) encoder, builds/loads a FAISS index, retrieves top‑k quotes, and calls a Gemini model to synthesize a structured JSON answer.

- **RAG evaluation**
  - `scripts/evaluate.py` – runs a small RAGAS evaluation (faithfulness, answer relevancy) on a few test queries and writes results to `data/evaluation_results.csv` (or `data/evaluation_error.txt` on failure).

- **Streamlit app**
  - `app.py` – Streamlit interface for entering queries, running the RAG pipeline, and visualizing retrieved quotes and the model’s JSON response.

- **Short discussion of evaluation results**
  - See the section **“Evaluation results (short discussion)”** below.

> **Note**: A separate short video will demonstrate a code walkthrough (data prep, training, RAG, evaluation) and testing the Streamlit app with the example queries from the assignment.

### Setup instructions

- **Install dependencies**

```bash
pip install -r requirements.txt
```

- **Environment variables**

Create a `.env` file in the project root with:

```env
# Used by the Streamlit app / RAG pipeline (Gemini)
GEMINI_API_KEY=your-gemini-key-here

# Optional: used by data generation / evaluation scripts that still rely on OpenAI
OPENAI_API_KEY=sk-your-openai-key-here
```

I’m using **Gemini** for the Streamlit app and RAG generation, and **OpenAI** only for synthetic query generation / evaluation if a key with quota is available.

- **Run preprocessing and training**

```bash
python scripts/preprocess.py
python scripts/generate_genq.py
python scripts/train.py
```

- **Run RAG evaluation (RAGAS)**

```bash
python scripts/evaluate.py
```

This writes results to `data/evaluation_results.csv`.  
If evaluation fails due to missing / exhausted LLM quota, the script writes a human‑readable note to `data/evaluation_error.txt`.

- **Launch the Streamlit app**

```bash
streamlit run app.py
```

### Project structure

- `scripts/preprocess.py` – data cleaning and tagging.
- `scripts/generate_genq.py` – synthetic query generation for fine-tuning.
- `scripts/train.py` – embedding model fine-tuning.
- `scripts/rag_pipeline.py` – FAISS indexing and RAG logic + Gemini call.
- `scripts/evaluate.py` – RAGAS evaluation script.
- `app.py` – Streamlit dashboard.
- `data/` – processed quotes, FAISS index, evaluation artefacts.
- `models/` – fine‑tuned sentence-transformer model.

### Evaluation results (short discussion)

- I run RAGAS with a small set of queries similar to the examples in the assignment:
  - “Quotes about insanity attributed to Einstein”
  - “Motivational quotes tagged ‘accomplishment’”
  - “All Oscar Wilde quotes with humor”
- The evaluation focuses on:
  - **Faithfulness** – the JSON answers should stay close to the retrieved `semantic_text` fields.
  - **Answer relevancy** – the synthesized summaries should match the intent of the queries.
- On my runs:
  - When the fine‑tuned model and Gemini key are available, the scores show that retrieved quotes are generally relevant and the summaries stay grounded in the input quotes.
  - When evaluation fails (e.g., due to quota limits), I log a clear explanation in `data/evaluation_error.txt` so it’s obvious that the issue is environment‑related, not a silent bug in the pipeline.

### Assumptions and design decisions

- **Dataset**: I assume the `Abirate/english_quotes` dataset is sufficient for learning a useful quote representation without extra external data.
- **Model choice**:
  - I fine‑tuned `all-MiniLM-L6-v2` because it is relatively small and fast but works well for semantic similarity.
  - For generation, I use a single explicit Gemini model (`models/gemini-2.5-flash`) configured via `GEMINI_API_KEY` so it’s easy to change in one place if needed.
- **Indexing**: I use a simple FAISS `IndexFlatL2` index for clarity. More advanced indices (IVF, HNSW) are possible but would add complexity that doesn’t change the core logic for this assignment.
- **JSON output**: The RAG generation returns a structured JSON with:
  - A `quotes` list (including quote text, author, tags, similarity score, and a short thematic summary).
  - A `summary` field that explains the overall answer.

### Challenges faced

- **API key and model availability**:
  - Gemini model versions and names change over time. Initially I experimented with multiple model names and listing models, but for the final version I simplified to a single, explicit model constant in `scripts/rag_pipeline.py` to keep the code readable and easy to reason about.
- **LLM quotas / reliability**:
  - RAGAS and synthetic query generation depend on external LLMs (OpenAI / Gemini). To avoid silent failures, I added error handling that:
    - Writes a descriptive error file when evaluation cannot run.
    - Falls back to showing retrieved quotes in the Streamlit app if generation fails.
- **Dataset size and runtime**:
  - The original dataset is fairly large, so I focus on a realistic pipeline that can run on a typical laptop (single epoch fine‑tuning, modest batch size, caching FAISS index to disk).

### Notes on usage and testing

- For the demo video, I plan to:
  - Show the preprocessing and training scripts briefly.
  - Run the RAG evaluation script and open the CSV / error file.
  - Start the Streamlit app and test it on:
    - “Quotes about insanity attributed to Einstein”
    - “Motivational quotes tagged ‘accomplishment’”
    - “All Oscar Wilde quotes with humor”
  - Inspect the JSON response and the retrieved quotes in the UI.

All code is organized into small, modular functions so that individual steps (preprocessing, training, retrieval, generation, evaluation) can be tested and debugged independently.
