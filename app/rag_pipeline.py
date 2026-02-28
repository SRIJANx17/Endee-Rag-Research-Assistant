from transformers import pipeline
from app.embeddings import generate_embedding
from app.endee_client import search_vector

# Load HuggingFace model once
generator = pipeline(
    "text2text-generation",
    model="google/flan-t5-base"
)

def ask_question(question: str):
    # 1️⃣ Convert query to embedding
    query_embedding = generate_embedding(question)

    # 2️⃣ Search in Endee
    results = search_vector(query_embedding)

    # 3️⃣ Build context
    context = "\n".join(
        [item["metadata"]["text"] for item in results["results"]]
    )

    # 4️⃣ Build prompt
    prompt = f"""
    Answer the question using the context below.

    Context:
    {context}

    Question:
    {question}
    """

    # 5️⃣ Generate response
    response = generator(prompt, max_length=300)

    return response[0]["generated_text"]