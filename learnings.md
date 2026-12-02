# RAG Project Learnings & Research Notes

## Day 1 Learning Journey

Before starting implementation, I first focused on understanding the fundamentals of Large Language Models (LLMs), Fine-Tuning, In-Context Learning, and Retrieval-Augmented Generation (RAG).

---
Source --> CampusX
---

# Understanding Large Language Models (LLMs)

Large Language Models store knowledge inside their trained parameters (weights).

During training, the model learns patterns from huge amounts of text data and stores that knowledge numerically inside these parameters.

This stored knowledge is called:

```text
Parametric Knowledge
```

### Knowledge Flow

```text
Training Data
      ↓
Model Training
      ↓
Weights / Parameters
      ↓
Knowledge Storage
```

Generally:

```text
More Parameters
      ↓
More Knowledge Capacity
      ↓
More Powerful Model
```

---

# How LLMs Access Knowledge

The main way to access knowledge stored inside an LLM is through prompting.

```text
Prompt
   ↓
LLM
   ↓
Response
```
```

The model retrieves information from its parametric knowledge and generates a response.

---

# Problems with Traditional LLMs



## 1. Private Data Problem

LLMs cannot answer questions about documents that were never included in their training data.
---

## 2. Recent Information Problem

Models are trained at a fixed point in time.

Any information created after training is unknown to the model.
---

## 3. Hallucination Problem

Sometimes the model does not know the correct answer but still generates a response.
```

---

# Fine-Tuning as a Solution

One traditional solution to these limitations is Fine-Tuning.

Fine-Tuning means taking a pre-trained model and training it again using smaller domain-specific data.

```text
Pretrained Model
      ↓
Domain Data
      ↓
Additional Training
      ↓
Fine-Tuned Model
```

---

## Problems with Fine-Tuning

#### Expensive

Requires computational resources such as GPUs.

#### Technical Complexity

#### Repeated Training

Whenever documents change, retraining is required again.

Because of these drawbacks, a different approach is preferred in industry.

---

# In-Context Learning

Modern LLMs can learn patterns from examples provided inside the prompt.

This approach is called:

```text
In-Context Learning (ICL)
```

Example:

```text
Task:
Identify entities.

Example 1:
Elon Musk founded SpaceX.

Output:
Elon Musk → Person
SpaceX → Organisation

Example 2:
The Red Fort is in Delhi.

Output:
Red Fort → Location
Delhi → Location

Now identify entities from:

Sundar Pichai leads Google.
```

The model learns the pattern from examples and applies it to new data without retraining.

---

# Introduction to Retrieval-Augmented Generation (RAG)

Consider a scenario where a user wants to ask questions about a YouTube video.

The transcript may contain information unavailable in the LLM's training data.

Instead of retraining the model, the transcript can be supplied as external context.

This technique is called:

```text
Retrieval-Augmented Generation (RAG)
```

Definition:

RAG is a technique that enhances an LLM by retrieving relevant external information and providing it as context during question answering.

---

# What is RAG?

```text
Question + Context
        ↓
      Prompt
        ↓
       LLM
        ↓
     Response
```

Unlike traditional LLM usage, RAG combines:

- User question
- Retrieved information
- LLM reasoning

to generate more accurate responses.

---

# Complete RAG Pipeline

A RAG system consists of four major stages:

```text
1. Indexing
2. Retrieval
3. Augmentation
4. Generation
```

---

# Phase 1: Indexing

Indexing is the process of creating an external knowledge base.

## 1.1 Document Ingestion

Load knowledge sources into memory.

Possible sources:

- PDFs
- Word Files
- Websites
- Blog Articles
- YouTube Transcripts


---

## 1.2 Text Chunking

Large documents are broken into smaller chunks.

```text
Large Document
      ↓
Chunk 1
Chunk 2
Chunk 3
```

This improves retrieval quality.

---

## 1.3 Embedding Generation

Each chunk is converted into a dense vector representation.

```text
Chunk
   ↓
Embedding Model
   ↓
Vector
```

Example:

```text
"What is AI?"
```

↓

```text
[0.245, -0.553, 0.672, ...]
```

Embeddings capture semantic meaning.

---

## 1.4 Vector Storage

Store:

- Embeddings
- Original Text
- Metadata

Example:

```python
{
    "source": "rbi_handbook.pdf",
    "page": 56,
    "document_type": "regulation"
}
```

---

# Phase 2: Retrieval

The retrieval system finds the most relevant chunks for a user query.

Example:

Stored vectors:

```text
Vector 1 → Delhi Information
Vector 2 → Delhi Tourism
Vector 3 → Mumbai Information
Vector 4 → Pune Information
```

Question:

```text
Tell me about Delhi
```

Retrieved:

```text
Vector 1
Vector 2
```

because they are semantically similar.

---

## Retrieval Steps

### Step 1

Convert query to embedding.

```text
Question
   ↓
Embedding
```

### Step 2

Perform semantic similarity search.

---

### Step 3

Rank retrieved chunks.

---

### Step 4

Select best chunks as context.

---

# Phase 3: Augmentation

Create a prompt using:

- User Question
- Retrieved Context

Example:

```text
Context:
[Retrieved Chunks]

Question:
What is AI RMF?
```

---

# Phase 4: Generation

The constructed prompt is sent to the LLM.

```text
Context + Question
        ↓
       LLM
        ↓
     Response
```

---

# Assignment Understanding

The assignment requirements were:

1. Build a RAG system using provided PDFs.
2. Retrieve information accurately.
3. Prevent hallucinations.
4. Return:

```text
I don't know.
```

for out-of-context questions.

This made RAG the ideal solution.

---

# PDF Analysis & Inspection

Before coding, all provided PDFs were analysed.

## PDFs Provided

### PDF 1

Research Paper

Contents:

- Research content
- Graphs
- Formulas
- Diagrams
- Tables

Statistics:

```text
Pages: 31
Size : 828 KB
```

---

### PDF 2

Financial Results

Contents:

- Tables
- Financial figures
- Numerical values

Statistics:

```text
Pages: 13
Size : 684 KB
```

---

### PDF 3

GitLab Code of Business Conduct & Ethics

Contents:

- Policies
- Ethics guidelines
- Governance information

Statistics:

```text
Pages: 11
Size : 398 KB
```

---

### PDF 4

NIST AI Risk Management Framework

Contents:

- Framework guidelines
- Charts
- Diagrams
- Tables

Statistics:

```text
Pages: 48
Size : 1901 KB
```

---

### PDF 5

RBI Handbook

Contents:

- Regulations
- Financial Rules
- Tables
- Text

Statistics:

```text
Pages: 74
Size : 828 KB
```

---

# Dataset Statistics

```text
Total PDFs  : 5
Total Pages : 177
```

---

# Key Findings

## Finding 1

All PDFs are machine-readable.

Conclusion:

```text
OCR not required.
```

Using OCR would only increase processing overhead.

---

## Finding 2

Documents are heterogeneous.

Document Types:

- Regulation
- Policy
- Framework
- Research
- Financial Statement

Metadata storage becomes important.

```

---

## Finding 3

Tables represent the highest extraction risk.

Example:

Original:

```text
Revenue 2024
500 Cr
```

Can become:

```text
Revenue
500
2024
Cr
```

Relationships may be lost.

Financial documents may require:

```python
pdfplumber
```

for better extraction.

---

## Finding 4

Research papers contain equations.

Example:

```text
KL(q||p)
```

can become:

```text
KL q p
```

This may impact mathematical retrieval.

For the assignment scope, this limitation is acceptable.

---

## Finding 5

Page Numbers Must Be Preserved

Without page numbers:

```text
Answer Found
```

With page numbers:

```text
Answer Found in rbi.pdf Page 50
```

This improves traceability and trust.

---

## Finding 6

Text Cleaning Is Necessary

Observed:

- Unicode control characters
- Broken words
- Hyphenated words

Example:

```text
research-
paper
```

Converted to:

```text
research paper
```

before chunking.

---

# Chunking Insights

Based on document inspection:

| Document Type | Recommended Chunk Size |
|----------|----------|
| RBI Regulations | 800-1000 |
| NIST Framework | 800-1000 |
| Research Paper | 1000 |
| Financial Statement | 1200 |
| Ethics Policy | 600-800 |

Final Project Configuration:

```python
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200
```

---

# Embedding Model Analysis

Data Categories:

- Regulations
- Policies
- Research Papers
- AI Frameworks
- Financial Documents

Selected Model:

```python
sentence-transformers/all-MiniLM-L6-v2
```

Reasons:

✅ Free

✅ Local Execution

✅ Lightweight

✅ CPU Friendly

✅ Fast

✅ Good Retrieval Performance

---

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