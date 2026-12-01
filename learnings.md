# RAG Project Learnings & Technical Documentation

## Project Overview

This project focuses on building a Retrieval-Augmented Generation (RAG) system capable of answering questions from a set of PDF documents while minimising hallucinations.

The primary objective was:

- Extract information from multiple PDFs
- Index document content efficiently
- Retrieve context relevant to a user's query
- Generate answers only from the retrieved context
- Return "I don't know." when information is not available within the documents

---

# Problem Statement

Traditional Large Language Models have certain limitations:

- They rely on pre-trained knowledge.
- They may hallucinate answers.
- They cannot directly access private documents.
- Their answers are not always traceable to a source.

To overcome these limitations, a RAG architecture was implemented.

---

# Documents Used

The knowledge base consists of five PDF documents:

1. Research Paper (LCMM-VAE)
2. Financial Statement
3. GitLab Code of Business Conduct & Ethics
4. NIST AI Risk Management Framework (AI RMF)
5. RBI Handbook of Regulations

### Statistics

| Metric | Value |
|----------|----------|
| Total PDFs | 5 |
| Total Pages | 177 |
| Extracted Pages | 173 |
| Total Chunks | 546 |

---

# High-Level Architecture

```text
PDF Documents
      ↓
Text Extraction
      ↓
Text Cleaning
      ↓
Chunking
      ↓
Embeddings
      ↓
FAISS Vector Store
      ↓
Retriever
      ↓
Threshold Check
      ↓
Gemini LLM
      ↓
Answer / I Don't Know
```

---

# Project Structure

```text
rag-project/
│
├── data/
│
├── vectorstore/
│
├── src/
│   ├── config.py
│   ├── ingestion.py
│   ├── chunking.py
│   ├── embeddings.py
│   ├── retriever.py
│   ├── rag_pipeline.py
│   └── batch_test.py
│
├── questions.txt
├── requirements.txt
├── .env
└── README.md
```

---

# Step 1: PDF Ingestion

## Purpose

The first phase involved extracting text from PDF documents.

File:

```text
ingestion.py
```

Library Used:

```python
pymupdf
```

## Why PyMuPDF?

### Advantages

- Fast
- Lightweight
- Free
- Excellent support for machine-readable PDFs

### Alternatives Considered

- PyPDF2
- pdfplumber
- OCR-based solutions

### Reason for Selection

The provided PDFs already contained extractable text, making OCR unnecessary.

---

# Metadata Handling

Each page was stored along with metadata.

Example:

```python
{
    "source": "nist.ai.100-1.pdf",
    "page": 8
}
```

### Importance

This metadata enables:

- Source citation
- Page-level traceability
- Easier debugging

---

# Step 2: Text Cleaning

## Problem Encountered

Raw PDF text contained:

- Multiple spaces
- Unwanted line breaks
- Broken words
- Hidden Unicode characters

## Solution

A dedicated cleaning function was implemented:

```python
clean_text()
```

This improved chunk quality and retrieval performance.

---

# Step 3: Chunking

File:

```text
chunking.py
```

Library Used:

```python
RecursiveCharacterTextSplitter
```

Configuration:

```python
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200
```

---

## Why Chunking?

Embedding an entire document at once is ineffective.

Instead:

```text
Document
    ↓
Smaller Chunks
    ↓
Embeddings
```

This improves retrieval accuracy.

---

# Why Overlap?

Without overlap:

```text
Chunk 1:
The RBI issued new guidelines regarding...

Chunk 2:
...lending practices and compliance.
```

Important context may be split across boundaries.

Using overlap ensures context continuity.

---

# Chunking Results

```text
Input Documents : 173
Output Chunks   : 546
```

Chunk Statistics:

```text
Smallest Chunk : 76
Largest Chunk  : 1000
Average Chunk  : 835.86
```

---

# Step 4: Embeddings

File:

```text
embeddings.py
```

Model Used:

```python
sentence-transformers/all-MiniLM-L6-v2
```

---

# What are Embeddings?

Embeddings convert text into numerical vectors.

Example:

```text
"What is AI RMF?"
```

↓

```text
[0.245, -0.553, 0.672, ...]
```

These vectors enable semantic similarity comparisons.

---

# Why MiniLM-L6-v2?

### Advantages

- Free
- Lightweight
- CPU Friendly
- Fast inference
- Good retrieval quality

### Alternatives Considered

- OpenAI Embeddings
- BGE Models
- Instructor Models

### Reason for Selection

The project required:

- No cost
- Low resource usage
- Local execution

MiniLM satisfied all requirements.

---

# Step 5: Vector Database

Library:

```python
FAISS
```

Purpose:

```text
Store embeddings
Perform similarity search
```

---

# Why FAISS?

### Advantages

- Free
- Local execution
- Fast retrieval
- Industry-standard vector search library

### Alternatives Considered

- Pinecone
- ChromaDB
- Weaviate

### Reason for Selection

The assignment required a lightweight system with no cloud dependency.

---

# Step 6: Retriever

File:

```text
retriever.py
```

Purpose:

```text
Query FAISS
Return top matching chunks
```

Configuration:

```python
TOP_K_RESULTS = 5
```

---

# Similarity Search

When a query is entered:

```text
"What is AI RMF?"
```

the retriever performs:

```text
Question
    ↓
Embedding
    ↓
Vector Search
    ↓
Top K Chunks
```

---

# Understanding Similarity Scores

Example:

Relevant Query:

```text
What is AI RMF?
```

Score:

```text
0.611
```

Irrelevant Query:

```text
Who won FIFA World Cup 2022?
```

Score:

```text
1.620
```

Observation:

```text
Lower score = better match
Higher score = weaker match
```

---

# Step 7: Threshold Logic

Requirement:

```text
Answer only from documents.
If unavailable, return:
"I don't know."
```

Configuration:

```python
SIMILARITY_THRESHOLD = 1.0
```

Logic:

```python
if score > threshold:
    return "I don't know."
```

---

# Why Threshold Filtering?

Without thresholding:

An unrelated question such as:

```text
Who won FIFA World Cup 2022?
```

would still retrieve the nearest chunk even though no relevant information exists.

Threshold filtering prevents this issue.

---

# Step 8: Large Language Model

Model Used:

```text
Gemini 3.5 Flash Lite
```

---

# Why Gemini 3.5 Flash Lite?

### Advantages

- Free Tier Available
- Fast responses
- Suitable for Question Answering
- Easy API integration

### Alternatives Considered

- Grok
- OpenAI GPT
- Claude
- Local Models

### Reason for Selection

Provided an excellent balance between:

- Performance
- Cost
- Ease of integration

---

# Prompt Engineering

Prompt Used:

```text
Answer ONLY from the provided context.

Do not use external knowledge.

If the answer is not present in the provided context,
reply exactly:

I don't know.
```

---

# Challenges Encountered

## Challenge 1: LangChain Import Changes

Error:

```text
ModuleNotFoundError
```

Solution:

Updated imports to newer LangChain versions.

---

## Challenge 2: PyMuPDF Deprecation

Warning:

```text
fitz is deprecated
```

Solution:

Migrated to:

```python
import pymupdf
```

---

## Challenge 3: Chunk Size Selection

Observation:

Large chunks caused token truncation.

Approach:

Tested multiple chunk sizes.

Final Configuration:

```python
chunk_size = 1000
chunk_overlap = 200
```

---

## Challenge 4: Threshold Misconfiguration

Initial threshold:

```python
0.50
```

Issue:

Legitimate answers were incorrectly rejected.

Solution:

Analysed retrieval scores and adjusted threshold.

Final:

```python
SIMILARITY_THRESHOLD = 1.0
```

---

## Challenge 5: Gemini Model Availability

Issue:

Some Gemini models returned:

```text
404 Model Not Found
```

and

```text
503 Unavailable
```

Solution:

Switched to:

```text
Gemini 3.5 Flash Lite
```

---

# Major Learnings

## Retrieval-Augmented Generation

Learned the complete RAG workflow.

---

## Document Processing

Learned how PDF data is extracted and cleaned.

---

## Chunking Strategies

Learned:

- Why chunk size matters
- Why overlap matters
- Impact on retrieval quality

---

## Embeddings

Learned how text is converted into vectors for semantic search.

---

## Vector Databases

Learned how FAISS stores and retrieves embeddings efficiently.

---

## Prompt Engineering

Learned how prompt design influences answer quality and hallucination prevention.

---

## Hallucination Reduction

Learned how threshold-based filtering reduces false responses.

---

# Validation Results

### Relevant Query

Question:

```text
What is AI RMF?
```

Result:

✅ Correct answer generated

✅ Correct source retrieved

---

### Irrelevant Query

Question:

```text
Who won FIFA World Cup 2022?
```

Result:

✅ I don't know.

---

# Final Outcome

Successfully built a Retrieval-Augmented Generation (RAG) system capable of:

- Processing multiple PDFs
- Creating vector embeddings
- Performing semantic search
- Answering user questions from retrieved context
- Providing source references
- Returning "I don't know." for out-of-context queries
- Reducing hallucinations through threshold-based filtering

This project provided practical experience with:

- Generative AI
- RAG Architecture
- Vector Databases
- Embeddings
- Information Retrieval
- Prompt Engineering
- Production-Oriented Debugging