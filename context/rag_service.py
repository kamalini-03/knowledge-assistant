from .retriever import load_chunks, retrieve_relevant_chunks
from .reranker import rerank_chunks
from .context_builder import build_context
from .vector_store import load_vector_store
from prompts.prompt_v1 import create_prompt
from llm.gemini import generate_answer

def answer_question(question: str) -> dict:
    """
    Run the complete RAG pipeline for a user question.

    The pipeline retrieves relevant chunks, reranks them,
    builds the reference context, creates the RAG prompt,
    and sends the prompt to Gemini.
    """

    # Loading the saved FAISS index
    index = load_vector_store("vector_store/index.faiss")

    # Loading the saved chunks and metadata
    chunks = load_chunks("vector_store/chunks.json")

    # Retrieving the top semantic candidates from FAISS
    candidates = retrieve_relevant_chunks(
        question,
        index,
        chunks,
        top_k=5
    )

    # Re-ranking the retrieved candidates and keep the best 3
    results = rerank_chunks(
        question,
        candidates,
        top_k=3
    )

    # Building the reference context from the retrieved chunks
    context = build_context(results)

    # Creating the final RAG prompt
    prompt = create_prompt(
        question,
        context
    )

    # Sending the prompt to Gemini
    answer = generate_answer(prompt)

    # Returns the answer and source information
    return {
        "answer": answer,
        "sources": results,
    }