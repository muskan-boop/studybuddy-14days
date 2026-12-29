# Day 8 – Document Loading and Summarisation

## 1. Objective
Learn how to load PDF, website and text documents
and summarise them using LangChain.

## 2. Document Loading
Implemented three document loaders:

- PyPDFLoader – Loads PDF documents.
- WebBaseLoader – Loads website content.
- TextLoader – Loads text files.

## 3. Summarisation Techniques

### Stuff Method
- Combines document content into one prompt.
- Sends the content to the LLM in one call.
- Suitable for smaller documents.

### Map-Reduce Method
- Splits documents into smaller chunks.
- Summarises each chunk separately.
- Combines the summaries into a final summary.
- Useful for larger documents.

## 4. StudyBuddy Integration

Created:
- Studybuddy/loaders.py
- Summarisation chain in Studybuddy/chains.py
- Summarise My Notes button in app.py

## 5. Testing
Successfully tested the summarisation feature
using the first three pages of the PDF.

StudyBuddy generated a structured summary
containing important concepts and revision points.

## 6. Learning Outcome
Learned document loading, text processing,
and AI-powered document summarisation.