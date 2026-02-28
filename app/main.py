from fastapi import FastAPI
from app.rag_pipeline import ask_question
from app.pdf_loader import load_pdf
from app.embeddings import generate_embedding
from app.endee_client import insert_vector
import uuid

app = FastAPI(title="Endee RAG Research Assistant (HF Version)")

@app.post("/upload_pdf")
def upload_pdf(path: str):
    text = load_pdf(path)

    chunks = text.split("\n\n")

    for chunk in chunks:
        if len(chunk.strip()) == 0:
            continue

        vector = generate_embedding(chunk)

        insert_vector(
            vector_id=str(uuid.uuid4()),
            vector=vector,
            metadata={"text": chunk}
        )

    return {"message": "PDF indexed successfully"}

@app.get("/ask")
def ask(query: str):
    answer = ask_question(query)
    return {"answer": answer}