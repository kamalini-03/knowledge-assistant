def build_context(chunks: list[dict]) -> str:
    """
    Combine retrieved chunks into a single context string.

    Page information is included so the source of each
    piece of information remains traceable.
    """
    context_parts = []
    # Adding each retrieved chunk to the context
    for chunk in chunks:
        context_parts.append(
            f"[Page {chunk['page_number']}]\n"
            f"{chunk['text']}"
        )

    # Separating individual chunks clearly
    return "\n\n---\n\n".join(context_parts)