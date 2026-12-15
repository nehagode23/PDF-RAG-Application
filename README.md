RAG Application
Technologies Used:
- Python
- Streamlit (frontend)
- Qdrant (vector database)
- Inngest (orchestration and observability)
- LlamaIndex (ingesting PDFs)
- OpenAI

## Development

Install dependencies:

```bash
uv sync
```

Run the FastAPI app that serves the Inngest functions (terminal 1):

```bash
uv run uvicorn pdf_rag_application.main:app --port 8000
```

Run the Inngest dev server and point it at the app (terminal 2):

```bash
npx inngest-cli@latest dev -u http://127.0.0.1:8000/api/inngest
```

The dev server UI is available at http://127.0.0.1:8288. Functions live in
`src/pdf_rag_application/functions/` and are registered in
`src/pdf_rag_application/functions/__init__.py`.
