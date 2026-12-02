Step 1: Configuration
    MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

    VECTOR_STORE_PATH = "vectorstore"

    CHUNK_SIZE = 1000

    CHUNK_OVERLAP = 200

    TOP_K_RESULTS = 5

    SIMILARITY_THRESHOLD = 1.0

    GEMINI_MODEL = "gemini-3.5-flash-lite"


Step 2: PDF Ingestion
    ingestion.py
    main function load_documents()

Step 3: Chunking

Step 4: Embeddings