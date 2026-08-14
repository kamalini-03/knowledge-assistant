import faiss
import numpy as np

def create_vector_store(embeddings):
    """
    Create a FAISS index from the provided embeddings.
    """
    # Converting embeddings into a NumPy array
    embeddings = np.asarray(embeddings, dtype="float32")

    # Getting the number of dimensions in each embedding
    dimension = embeddings.shape[1]

    # Creating a FAISS index using L2 distance
    index = faiss.IndexFlatL2(dimension)

    # Adding all embeddings to the index
    index.add(embeddings)
    return index

def search_vector_store(index, query_embedding, top_k: int = 3):
    """
    Search the FAISS index and return the closest vector positions.
    """
    # Converting the query embedding into the format as expected by FAISS
    query_embedding = np.asarray(
        [query_embedding],
        dtype="float32"
    )

    # Searching for the top-k closest vectors
    distances, indices = index.search(
        query_embedding,
        top_k
    )
    return distances[0], indices[0]

def save_vector_store(index, file_path: str):
    """
    Save the FAISS index to a file.
    """
    # Saving the FAISS index to disk
    faiss.write_index(index, file_path)

def load_vector_store(file_path: str):
    """
    Load a saved FAISS index from disk.
    """
    # Loading the FAISS index
    return faiss.read_index(file_path)        