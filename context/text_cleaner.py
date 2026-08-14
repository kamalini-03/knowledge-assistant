import re
from collections import Counter

def clean_page_text(text: str) -> str:
    """
    Clean extracted PDF text while preserving meaningful content.
    """

    # Normalizing repeated whitespace
    text = re.sub(r"\s+", " ", text)

    # Removing spaces before common punctuation
    text = re.sub(r"\s+([.,;:!?])", r"\1", text)

    # Removing spaces around brackets
    text = re.sub(r"\[\s+", "[", text)
    text = re.sub(r"\s+\]", "]", text)

    # Removing spaces around parentheses
    text = re.sub(r"\(\s+", "(", text)
    text = re.sub(r"\s+\)", ")", text)

    return text.strip()

def detect_repeated_lines(pages: list[dict],min_occurrences: int = 3) -> set[str]:
    """
    Detect lines that repeatedly appear near the top or bottom
    of multiple pages.

    These are treated as likely headers or footers.
    """
    candidate_lines = []

    # Examine the beginning and ending of each page so it reduces the risk of deleting meaningful text.
    for page in pages:
        lines = [
            line.strip()
            for line in page["raw_text"].splitlines()
            if line.strip()
        ]

        # Considering the first 3 lines as possible headers
        candidate_lines.extend(lines[:3])

        # Considering the last 3 lines as possible footers
        candidate_lines.extend(lines[-3:])

    # Normalizing lines before counting them
    normalized_lines = []

    for line in candidate_lines:
        normalized = re.sub(r"\s+", " ", line).strip().lower()

        # Ignors very short lines such as page numbers
        if len(normalized) >= 15:
            normalized_lines.append(normalized)

    # Counts how often each candidate appears
    line_counts = Counter(normalized_lines)

    # Keep lines that appear repeatedly
    repeated_lines = {
        line
        for line, count in line_counts.items()
        if count >= min_occurrences
    }

    return repeated_lines


def clean_pages(pages: list[dict]) -> list[dict]:
    """
    Remove repeated headers and footers, then clean page text.
    """
    # Detects repeated lines across the document
    repeated_lines = detect_repeated_lines(pages)
    cleaned_pages = []
    for page in pages:
        raw_text = page["raw_text"]
        cleaned_lines = []
        for line in raw_text.splitlines():
            stripped_line = line.strip()

            # Normalizing the line for comparison
            normalized_line = re.sub(
                r"\s+",
                " ",
                stripped_line
            ).strip().lower()

            # Skipping detected repeated header/footer lines
            if normalized_line in repeated_lines:
                continue

            cleaned_lines.append(stripped_line)

        # Rebuild the page text
        cleaned_text = " ".join(cleaned_lines)

        # Apply normal text cleaning
        cleaned_text = clean_page_text(cleaned_text)

        cleaned_pages.append(
            {
                "file_name": page["file_name"],
                "page_number": page["page_number"],
                "text": cleaned_text,
            }
        )

    return cleaned_pages