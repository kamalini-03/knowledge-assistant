def create_prompt(question: str, context: str) -> str:
    """
    Create the first version of the knowledge assistant prompt.
    """
    prompt = f"""
Answer the user's question using only the information provided in the reference context.

If the answer cannot be found in the reference context, say:
"I could not find the answer in the provided documents."

Do not make up information or use outside knowledge.

Reference Context:
{context}

User Question:
{question}

Answer:
"""

    return prompt.strip()