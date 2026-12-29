# Day 9 – Document Chunking and Embeddings

## 1. Objective

The objective of Day 9 was to understand document chunking, generate text embeddings, and explore how cosine similarity helps identify semantically related sentences.

## 2. Document Chunking

I loaded my documents using the document loader and experimented with three different chunk sizes.

| Chunk Size | Total Chunks |
|---|---:|
| 300 | 45,392 |
| 1000 | 7,167 |
| 2000 | 3,966 |

### Observations

- **300 characters:** Generated many small chunks, increasing the number of chunks significantly.
- **1000 characters:** Provided a reasonable balance between chunk size and the total number of chunks.
- **2000 characters:** Generated fewer chunks, but each chunk contained more information.

Some inspected chunk boundaries contained incomplete words or text fragments, particularly in the PDF's table of contents. This showed that chunking can sometimes divide text at awkward positions.

### Selected Chunk Size

I selected **1000 characters with 200 characters of overlap**.

Reason: It provides a balance between retaining sufficient context and avoiding an unnecessarily large number of chunks.

## 3. Text Embeddings

I used the `nomic-embed-text` embedding model through Ollama to convert six sentences into numerical vector representations.

Three sentences were related to Machine Learning, while the other three discussed unrelated topics.

## 4. Cosine Similarity Results

Some important similarity scores from the experiment:

| Sentence Pair | Similarity Score |
|---|---:|
| Machine Learning – Supervised Learning | 0.7068 |
| Machine Learning – Deep Learning | 0.6896 |
| Supervised Learning – Deep Learning | 0.6307 |
| Weather – Cricket | 0.5018 |
| Machine Learning – Cricket | 0.3945 |
| Machine Learning – Cooking | 0.3859 |

### Observations

- Machine-learning-related sentences generally received higher similarity scores.
- Unrelated sentences generally received lower scores.
- The weather and cricket sentences surprisingly received a score of 0.5018, showing that embeddings do not always perfectly distinguish unrelated topics.
- Cosine similarity helps compare the semantic meaning of sentences rather than relying only on exact word matches.

## 5. Key Learnings

1. Document chunking divides large documents into smaller, manageable pieces.
2. Chunk size affects the number of chunks and the amount of context retained.
3. Chunk overlap helps preserve contextual information between consecutive chunks.
4. Embeddings represent text as numerical vectors.
5. Cosine similarity measures how similar two vector representations are.
6. Embeddings are an important foundation for semantic search and Retrieval-Augmented Generation (RAG).

## 6. Conclusion

Today's experiment helped me understand how documents can be divided into chunks and converted into embeddings.

I also learned how cosine similarity can identify semantically related text, which is an important concept behind modern AI applications such as semantic search and RAG-based systems.