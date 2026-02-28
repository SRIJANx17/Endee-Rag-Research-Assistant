import requests
from app.config import ENDEE_URL, COLLECTION_NAME

def insert_vector(vector_id, vector, metadata):
    payload = {
        "id": vector_id,
        "vector": vector,
        "metadata": metadata
    }

    response = requests.post(
        f"{ENDEE_URL}/collections/{COLLECTION_NAME}/vectors",
        json=payload
    )
    return response.json()

def search_vector(query_vector, top_k=5):
    payload = {
        "vector": query_vector,
        "top_k": top_k
    }

    response = requests.post(
        f"{ENDEE_URL}/collections/{COLLECTION_NAME}/search",
        json=payload
    )
    print("STATUS:", response.status_code)
    print("RAW RESPONSE:", response.text)
    return response.text