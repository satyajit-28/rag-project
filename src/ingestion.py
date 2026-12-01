from pathlib import Path
import re

import pymupdf
from langchain_core.documents import Document


def clean_text(text: str) -> str:
    """
    Clean extracted PDF text by removing unwanted
    formatting and special characters.
    """

    # Remove invisible unicode characters
    text = re.sub(r"[\u200e\u200f\u202a-\u202e]", "", text)

    # Fix words split across lines
    text = re.sub(r"(\w+)-\n(\w+)", r"\1\2", text)

    # Replace multiple newlines with a single newline
    text = re.sub(r"\n+", "\n", text)

    # Replace multiple spaces with a single space
    text = re.sub(r" +", " ", text)

    return text.strip()


def extract_pdf(pdf_path: Path) -> list[Document]:
    """
    Extract text page by page from a PDF and
    preserve metadata.
    """

    documents: list[Document] = []

    pdf = pymupdf.open(pdf_path)

    for page_number in range(pdf.page_count):
        page = pdf.load_page(page_number)

        page_text = page.get_text()

        page_text = clean_text(page_text)

        if not page_text.strip():
            continue

        document = Document(
            page_content=page_text,
            metadata={
                "source": pdf_path.name,
                "page": page_number + 1,
            },
        )

        documents.append(document)

    pdf.close()

    return documents


def load_documents(data_directory: str) -> list[Document]:
    """
    Load all PDF files from the given directory.
    """

    all_documents: list[Document] = []

    pdf_files = Path(data_directory).glob("*.pdf")

    for pdf_file in pdf_files:
        print(f"\nProcessing: {pdf_file.name}")

        pdf_documents = extract_pdf(pdf_file)

        print(f"Pages extracted: {len(pdf_documents)}")

        all_documents.extend(pdf_documents)

    return all_documents


if __name__ == "__main__":

    documents = load_documents("data")

    print("\n" + "=" * 60)
    print(f"Total Pages Loaded: {len(documents)}")
    print("=" * 60)

    if documents:
        print("\nSample Metadata")
        print("-" * 20)

        print(f"Source : {documents[0].metadata['source']}")
        print(f"Page   : {documents[0].metadata['page']}")

        print("\nSample Content")
        print("-" * 20)

        print(documents[0].page_content[:500])
