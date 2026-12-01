from langchain_text_splitters import RecursiveCharacterTextSplitter

from ingestion import load_documents

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200


def create_chunks(documents):
    """
    Split documents into smaller chunks
    while preserving metadata.
    """

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""],
    )

    chunks = text_splitter.split_documents(documents)

    for index, chunk in enumerate(chunks):
        chunk.metadata["chunk_id"] = index

    return chunks


def display_chunk_statistics(chunks):
    """
    Display chunk statistics useful for validation.
    """

    chunk_lengths = [len(chunk.page_content) for chunk in chunks]

    print("\nChunk Statistics")
    print("-" * 30)
    print(f"Total Chunks   : {len(chunks)}")
    print(f"Smallest Chunk : {min(chunk_lengths)}")
    print(f"Largest Chunk  : {max(chunk_lengths)}")
    print(f"Average Chunk  : " f"{sum(chunk_lengths) / len(chunk_lengths):.2f}")


def display_source_summary(chunks):
    """
    Show source files present in chunks.
    """

    unique_sources = {chunk.metadata["source"] for chunk in chunks}

    print("\nSource Files")
    print("-" * 30)
    print(f"Total Sources : {len(unique_sources)}")

    for source in sorted(unique_sources):
        print(f"- {source}")


if __name__ == "__main__":

    documents = load_documents("data")

    print("\n" + "=" * 60)
    print(f"Total Documents Loaded : {len(documents)}")
    print("=" * 60)

    chunks = create_chunks(documents)

    display_chunk_statistics(chunks)

    display_source_summary(chunks)

    if chunks:

        print("\nSample Chunk Metadata")
        print("-" * 30)
        print(chunks[0].metadata)

        print("\nSample Chunk Content")
        print("-" * 30)
        print(chunks[0].page_content[:500])

        print("\nFirst 5 Chunk Metadata Entries")
        print("-" * 30)

        for index, chunk in enumerate(chunks[:5], start=1):
            print(f"Chunk {index}: " f"{chunk.metadata}")
