# RAG-Based Dataset Chatbot (College FAQ)

A Retrieval-Augmented Generation chatbot that answers **only** from a supplied dataset.
If the answer is not in the data, it replies: *"I could not find this information in the provided dataset."*

## Features
- CSV/JSON loading with missing-value and duplicate cleaning
- Sentence Transformers embeddings (cached on disk)
- FAISS cosine-similarity search with top-k and a similarity threshold
- Local open-weight LLM through Ollama (`llama3.2:3b`); Hugging Face and Groq are optional providers
- Two-layer hallucination guard: similarity threshold (LLM is not called when retrieval is weak) plus a strict grounded prompt (`temperature=0`)
- Streamlit chat UI with history, clear chat, loading spinner, error messages, retrieved sources and similarity scores

## Technology stack
Python, Pandas, Sentence Transformers (`all-MiniLM-L6-v2`), FAISS, Ollama (`llama3.2:3b`), Streamlit

## Architecture
User Question -> Embedding -> FAISS -> Top-k records (>= threshold) -> LLM prompt with context -> Grounded answer -> Streamlit

## Project structure
```
data/college_faq.csv      dataset
src/data_loader.py        load and clean data
src/preprocessing.py      records -> documents
src/embeddings.py         Sentence Transformers + cache
src/vector_store.py       FAISS index
src/retriever.py          top-k + threshold
src/llm.py                Ollama / Hugging Face / Groq
src/chatbot.py            RAG pipeline
app.py                    Streamlit UI
evaluate.py               generates test_report.md
```

## Installation
1. Install Python 3.10+ and [Ollama](https://ollama.com/download).
2. Download the model:
   ```bash
   ollama pull llama3.2:3b
   ```
3. Set up the project:
   ```bash
   python -m venv venv
   venv\Scripts\activate          # macOS/Linux: source venv/bin/activate
   python -m pip install -r requirements.txt
   ```

## Configuration
Ollama needs no key. Optional providers use environment variables (see `.env.example`); never commit real keys.

| Variable | Purpose |
|---|---|
| `LLM_PROVIDER` | `ollama` (default in the UI), `huggingface` or `groq` |
| `OLLAMA_MODEL` | default `llama3.2:3b` |
| `HF_TOKEN`, `HF_MODEL` | Hugging Face provider (can also be pasted in the sidebar) |
| `GROQ_API_KEY`, `GROQ_MODEL` | Groq provider |

## Run
```bash
python -m streamlit run app.py     # chat interface (make sure Ollama is running)
python evaluate.py                 # regenerates test_report.md
```
To evaluate with Ollama on Windows PowerShell: `$env:LLM_PROVIDER="ollama"` before `python evaluate.py`.

## Sample questions
| Question | Expected behavior |
|---|---|
| What courses are available? | Lists B.Tech, MBA, MCA with source record |
| Which programs can students study? | Paraphrase -> same courses record |
| Does the institution help students find jobs? | Paraphrase -> placement info |
| What is the hostel fee for international students? | Fallback message |
| What is the weather today? | Fallback message |

## Tuning
If valid questions are rejected, lower the similarity threshold in the sidebar (0.25-0.30). If unrelated questions get through, raise it (0.40+).

## Results
See `test_report.md` (12 test cases: factual, paraphrased and out-of-dataset) and the `screenshots/` folder.