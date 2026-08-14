import json
from .embedding import create_embeddings
from .vector_store import search_vector_store

def load_chunks(file_path: str) -> list[dict]:
    """
    Load the saved chunks and metadata from JSON.
    """
    # Opening the saved chunks file
    with open(file_path, "r", encoding="utf-8") as file:
        chunks = json.load(file)
    return chunks

def retrieve_relevant_chunks(question: str,index,chunks: list[dict],top_k: int = 3) -> list[dict]:
    """
    Find the most semantically relevant chunks for a question.
    """
    # Converting the user's question into an embedding
    query_embedding = create_embeddings([question])[0]

    # Searching the FAISS index
    distances, indices = search_vector_store(
        index,
        query_embedding,
        top_k=top_k
    )
    relevant_chunks = []

    # Converting FAISS results into the actual chunk data
    for distance, index_number in zip(distances, indices):

        # Ignore invalid FAISS positions
        if index_number == -1:
            continue
        chunk = chunks[index_number]

        # Adding the similarity distance to the metadata
        chunk = {
            **chunk,
            "distance": float(distance)
        }
        relevant_chunks.append(chunk)
    return relevant_chunks