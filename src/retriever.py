from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from config import (
    MODEL_NAME,
    VECTOR_STORE_PATH,
    TOP_K_RESULTS,
    SIMILARITY_THRESHOLD,
)


def load_embedding_model():
    """
    Load embedding model.
    """

    return HuggingFaceEmbeddings(
        model_name=MODEL_NAME,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )


def load_vector_store():
    """
    Load saved FAISS vector store.
    """

    embedding_model = load_embedding_model()

    vector_store = FAISS.load_local(
        VECTOR_STORE_PATH,
        embedding_model,
        allow_dangerous_deserialization=True,
    )

    return vector_store


def retrieve_documents(query: str):
    """
    Retrieve relevant documents and apply
    threshold filtering.
    """

    vector_store = load_vector_store()

    results = vector_store.similarity_search_with_score(
        query=query,
        k=TOP_K_RESULTS,
    )

    filtered_results = []

    for document, score in results:

        if score <= SIMILARITY_THRESHOLD:
            filtered_results.append((document, score))

    return filtered_results


def print_results(results):
    """
    Display retrieved chunks.
    """

    if not results:
        print("\nNo relevant context found.")
        print("Response: I don't know.")
        return

    print(f"\nRetrieved Chunks: {len(results)}")

    for index, (document, score) in enumerate(
        results,
        start=1,
    ):
        print("\n" + "=" * 60)

        print(f"Rank      : {index}")
        print(f"Score     : {score:.4f}")

        print(f"Source    : " f"{document.metadata['source']}")

        print(f"Page      : " f"{document.metadata['page']}")

        print(f"Chunk ID  : " f"{document.metadata['chunk_id']}")

        print("\nContent:")
        print(document.page_content[:300])


if __name__ == "__main__":

    while True:

        query = input("\nAsk a question (or type exit): ")

        if query.lower() == "exit":
            break

        results = retrieve_documents(query)

        print_results(results)
