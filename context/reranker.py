def rerank_chunks(question: str,chunks: list[dict],top_k: int = 3) -> list[dict]:
    """
    Rerank retrieved chunks using keyword overlap.

    The chunks are already semantically relevant because
    they came from FAISS. This step gives additional weight
    to chunks containing important words from the question.
    """
    # Converting the question into individual words
    question_words = set(question.lower().split())
    scored_chunks = []
    for chunk in chunks:
        # Converting the chunk text into individual words
        chunk_words = set(chunk["text"].lower().split())

        # Counting matching words
        keyword_score = len(
            question_words.intersection(chunk_words)
        )

        # Combining the original FAISS distance with the keyword score.
        final_score = keyword_score - chunk["distance"]

        scored_chunks.append(
            {
                **chunk,
                "keyword_score": keyword_score,
                "rerank_score": final_score,
            }
        )

    # Sorting from highest score to lowest score
    scored_chunks.sort(
        key=lambda item: item["rerank_score"],
        reverse=True
    )
    return scored_chunks[:top_k]