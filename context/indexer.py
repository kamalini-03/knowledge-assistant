from pathlib import Path
import json
from .chunker import create_chunks
from .embedding import create_embeddings
from .pdf_loader import load_pdf
from .vector_store import create_vector_store, save_vector_store

# Path to the reference document
PDF_PATH = Path("context/documents/employee_handbook.pdf")

def build_index():
    """
    Load the PDF, create chunks, generate embeddings,
    and build a FAISS vector index.
    """
    # Loading the PDF page by page
    pages = load_pdf(str(PDF_PATH))
    print(f"Loaded {len(pages)} pages.")

    # Splitting the pages into chunks
    chunks = create_chunks(pages)
    print(f"Created {len(chunks)} chunks.")

    # Extracting the text from each chunk
    texts = [chunk["text"] for chunk in chunks]

    # Generating an embedding for every chunk
    embeddings = create_embeddings(texts)
    print(f"Created {len(embeddings)} embeddings.")

    # Creating the FAISS vector store
    index = create_vector_store(embeddings)
    print("FAISS index created successfully.")
    return index, chunks


if __name__ == "__main__":
    index, chunks = build_index()

    # Creating the directory for the saved vector store
    vector_store_path = Path("vector_store")
    vector_store_path.mkdir(exist_ok=True)

    # Saving the FAISS index
    index_path = vector_store_path / "index.faiss"
    save_vector_store(index, str(index_path))
    # Saving the chunks and their metadata
    chunks_path = vector_store_path / "chunks.json"
    with open(chunks_path, "w", encoding="utf-8") as file:
        json.dump(chunks, file, ensure_ascii=False, indent=2)

    print(f"Chunks saved to: {chunks_path}")
    print("\nIndexing completed.")
    print(f"Total chunks indexed: {len(chunks)}")
    print(f"FAISS index saved to: {index_path}")