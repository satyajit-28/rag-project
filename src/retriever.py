from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from config import (
    MODEL_NAME,
    VECTOR_STORE_PATH,
    TOP_K_RESULTS,
)


def load_vector_store():
    """
    Load embedding model and FAISS vector store.
    This runs only once when the application starts.
    """

    embedding_model = HuggingFaceEmbeddings(
        model_name=MODEL_NAME,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )

    vector_store = FAISS.load_local(
        VECTOR_STORE_PATH,
        embedding_model,
        allow_dangerous_deserialization=True,
    )

    return vector_store


# Load once at startup
vector_store = load_vector_store()


def retrieve_documents(query: str):
    """
    Retrieve top matching chunks for a query.
    """

    results = vector_store.similarity_search_with_score(
        query,
        k=TOP_K_RESULTS,
    )

    return results


def print_results(results):
    """
    Display retrieved chunks.
    """

    if not results:
        print("\nNo results found.")
        return

    print(f"\nRetrieved Chunks: {len(results)}")

    for rank, (document, score) in enumerate(
        results,
        start=1,
    ):
        print("\n" + "=" * 60)

        print(f"Rank      : {rank}")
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

        print("\nRaw Scores")

        for _, score in results:
            print(score)

        print_results(results)
