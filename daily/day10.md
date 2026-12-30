# Day 10 – Vector Database & Retrieval

## Objective
Implemented a persistent vector database using ChromaDB to store document embeddings and retrieve relevant information from machine learning study materials.

## 1. Technologies Used
- Python
- LangChain
- ChromaDB
- Ollama
- nomic-embed-text

## 2. Document Processing
- Total documents loaded: 2,674
- Total chunks created: 7,167
- Chunk size: 1,000
- Chunk overlap: 200

## 3. ChromaDB Implementation

Implemented the following functions in `Studybuddy/kb.py`:

- `split_docs()`
- `get_embeddings()`
- `build_index()`
- `get_retriever()`

Used persistent storage through the `chroma_db/` directory.

Implemented batch processing with a batch size of 100 to store document chunks efficiently.

Added duplicate prevention by checking whether the vector database already contains documents.

## 4. Retrieval Experiments

### Experiment 1: Five Questions

Questions tested:

1. What is supervised learning?
2. What is unsupervised learning?
3. What is a decision tree?
4. What is feature extraction?
5. What is cross-validation?

Correct passages retrieved: [Fill in after manual verification]

### Experiment 2: k=2 vs k=6

Compared retrieval results using two and six chunks.

Observation: [Add your actual observation]

### Experiment 3: Similarity Search vs MMR

Compared normal similarity search with Maximum Marginal Relevance (MMR).

Observation: [Add your actual observation]

## 5. Key Learnings

- Understood how vector databases store embeddings.
- Learned how persistent vector storage works.
- Implemented semantic retrieval using ChromaDB.
- Understood the impact of the k parameter.
- Explored MMR for diverse document retrieval.

## 6. Outcome

Successfully created a persistent ChromaDB vector index containing 7,167 document chunks and implemented a retrieval system for StudyBuddy.