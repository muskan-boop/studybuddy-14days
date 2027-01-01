# Day 11 - Building the RAG Pipeline

## What I Learned
- Understanding Retrieval-Augmented Generation (RAG).
- Connecting ChromaDB with a retriever.
- Retrieving relevant document chunks using similarity search.
- Passing retrieved context to an LLM.
- Generating answers using only the provided study materials.
- Displaying source filenames and page numbers.

## Implementation
- Created Studybuddy/rag.py.
- Built a RAG chain using LangChain.
- Integrated the Ask My Notes feature into the Streamlit dashboard.
- Displayed retrieved sources alongside answers.

## Testing
Tested questions related to:
- Machine Learning
- Supervised Learning
- Deep Learning
- Training Data
- Classification Algorithms

Also tested unrelated questions to verify that StudyBuddy responds with "I don't know" when the answer is unavailable in the notes.

## Outcome
Successfully built and integrated the RAG-based Ask My Notes feature into StudyBuddy.
