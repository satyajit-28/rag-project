from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from ingestion import load_documents
from chunking import create_chunks
from config import MODEL_NAME, VECTOR_STORE_PATH


def load_embedding_model():
    """
    Load the embedding model.
    """

    return HuggingFaceEmbeddings(
        model_name=MODEL_NAME,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )


def create_vector_store(chunks):
    """
    Create a FAISS vector store from chunks.
    """

    embedding_model = load_embedding_model()

    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embedding_model,
    )

    return vector_store


def save_vector_store(vector_store):
    """
    Save FAISS vector store locally.
    """

    vector_store.save_local(VECTOR_STORE_PATH)

    print(f"\nFAISS index saved successfully " f"to '{VECTOR_STORE_PATH}'")


if __name__ == "__main__":

    print("\nLoading documents...")

    documents = load_documents("data")

    print(f"Documents Loaded : {len(documents)}")

    print("\nCreating chunks...")

    chunks = create_chunks(documents)

    print(f"Chunks Created : {len(chunks)}")

    print("\nCreating FAISS vector store...")

    vector_store = create_vector_store(chunks)

    print("Vector store created successfully.")

    save_vector_store(vector_store)

    print("\nEmbedding pipeline completed successfully.")
