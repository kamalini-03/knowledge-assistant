def create_chunks(pages: list[dict],chunk_size: int = 500,overlap: int = 100) -> list[dict]:
    """
    Split page text into overlapping word chunks.

    Each chunk keeps its page number and a unique chunk ID.
    """

    chunks = []
    chunk_id = 1

    # Processing each page separately
    for page in pages:
        words = page["text"].split()

        # Move forward by chunk_size - overlap words
        step = chunk_size - overlap

        # Creating chunks of the specified size
        for start in range(0, len(words), step):
            chunk_words = words[start:start + chunk_size]

            # Skipping the empty chunks
            if not chunk_words:
                continue

            chunks.append(
                {
                    "file_name": page["file_name"],
                    "chunk_id": chunk_id,
                    "page_number": page["page_number"],
                    "text": " ".join(chunk_words),
                }
            )

            chunk_id += 1

            # Stop when we reach the end of the page
            if start + chunk_size >= len(words):
                break

    return chunks