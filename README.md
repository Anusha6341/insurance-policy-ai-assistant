# Insurance RAG Assistant

AI-powered insurance assistant using LLMs, Sentence Transformers, FAISS, and Retrieval-Augmented Generation (RAG) to provide customer-friendly policy explanations and intelligent knowledge retrieval.

## Problem Statement

Insurance customers often struggle to understand complex policy terminology and lengthy documentation.

Examples:

- What is surrender value?
- What happens if I miss premium payment?
- How does fund switching work?
- Who can be added as a beneficiary?

This project helps generate simplified, customer-friendly responses using AI and domain-grounded retrieval.

---

## Features

✅ Policy explanation assistant  
✅ Insurance domain grounding  
✅ Semantic search using embeddings  
✅ Retrieval-Augmented Generation (RAG)  
✅ FAISS vector search  
✅ OpenAI integration  
🚧 PDF ingestion (coming next)  
🚧 Agentic workflows (future enhancement)  
🚧 Fine-tuned insurance assistant

---

## Tech Stack

- Python
- Flask
- OpenAI API
- Sentence Transformers
- FAISS
- NumPy
- python-dotenv

---

## Architecture

```text
Customer Question
        ↓
Flask API
        ↓
Sentence Transformer
(Create Embeddings)
        ↓
FAISS Similarity Search
        ↓
Retrieve Insurance Context
        ↓
OpenAI LLM
        ↓
Generate Response
```

---

## Project Structure

```text
insurance-rag-assistant/
│
├── app.py
├── faq_data.py
├── vector_store.py
├── prompt.py
├── .env.example
├── requirements.txt
└── README.md
```

---

## Installation

Clone repository:

```bash
git clone https://github.com/yourusername/insurance-rag-assistant.git

cd insurance-rag-assistant
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and set your API key (never commit `.env`):

```bash
cp .env.example .env
```

```env
OPENAI_API_KEY=your_api_key
```

Run application:

```bash
python app.py
```

---

## API Usage

Endpoint:

```text
POST /explain
```

Request:

```json
{
   "question":"What is surrender value?"
}
```

Response:

```json
{
   "answer":"Surrender value is the amount..."
}
```

---

## Example Questions

- What is surrender value?
- Explain fund switching
- What happens if premium payment is missed?
- Who can be beneficiary?
- Explain maturity benefits

---

## Future Roadmap

Phase 1:
- Prompt engineering

Phase 2:
- Domain grounding with FAQ retrieval

Phase 3:
- Embeddings + FAISS semantic search

Phase 4:
- Policy PDF ingestion

Phase 5:
- Full RAG implementation

Phase 6:
- Agentic insurance workflows

Phase 7:
- Insurance-specific fine tuning using QLoRA

---

## Learning Outcomes

This project demonstrates:

- LLM integration
- Prompt engineering
- Embeddings
- Semantic search
- RAG implementation
- AI engineering workflow design

---

Built as an AI Engineering BFS Insurance use case.
