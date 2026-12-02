import os

from dotenv import load_dotenv
from google import genai

from retriever import retrieve_documents
from config import (
    SIMILARITY_THRESHOLD,
    GEMINI_MODEL,
)

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))


def build_context(results):
    """
    Create context string from retrieved chunks.
    """

    context_parts = []

    for document, _ in results:

        source = document.metadata["source"]
        page = document.metadata["page"]

        context_parts.append(f"""
    SOURCE: {source}
    PAGE: {page}

    CONTENT:
    {document.page_content}
    """)

    return "\n\n".join(context_parts)


def build_sources(results):
    """
    Create source references.
    """

    sources = []

    for document, _ in results:
        source = f"{document.metadata['source']}" f" | Page {document.metadata['page']}"

        sources.append(source)

    return sorted(set(sources))


def answer_question(query: str):
    """
    End-to-end RAG pipeline.
    """

    results = retrieve_documents(query)

    if not results:
        return "I cannot answer this based on the provided documents."

    best_score = results[0][1]

    print(f"\nBest Score: {best_score:.4f}")

    # Out-of-context detection
    if best_score > SIMILARITY_THRESHOLD:
        return "I cannot answer this based on the provided documents."

    context = build_context(results)

    prompt = f"""
You are a strict-citation document question answering assistant.

Rules:

1. Answer ONLY using the provided context.

2. Every factual statement in your answer must include a citation.

3. Citation format:
   [filename | Page X]

4. Do not use external knowledge.

5. Do not make assumptions.

6. If the answer cannot be found in the provided context,
   reply exactly:

I cannot answer this based on the provided documents.

Context:
{context}

Question:
{query}
"""

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
    )

    answer = response.text.strip()

    sources = build_sources(results)

    source_text = "\n".join(f"- {source}" for source in sources)

    return f"{answer}\n\n" f"Sources:\n" f"{source_text}"
