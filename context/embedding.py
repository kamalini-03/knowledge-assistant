from sentence_transformers import SentenceTransformer

# Loading the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

def create_embeddings(texts: list[str]):
    """
    Convert a list of text strings into numerical vectors.
    """
    # Generating embeddings for all texts
    embeddings = model.encode(
        texts,
        show_progress_bar=True
    )
    return embeddings