from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma


# Split documents into smaller chunks
def split_docs(docs, chunk_size=1000):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=200,
        separators=["\n\n", "\n", " ", ""]
    )

    chunks = text_splitter.split_documents(docs)

    return chunks


# Initialize embedding model
def get_embeddings():

    embeddings = OllamaEmbeddings(
        model="nomic-embed-text"
    )

    return embeddings


# Build ChromaDB vector index
def build_index(chunks, persist_directory="chroma_db"):

    embeddings = get_embeddings()

    vector_store = Chroma(
        persist_directory=persist_directory,
        embedding_function=embeddings
    )

    if vector_store._collection.count() == 0:

        batch_size = 100

        for i in range(0, len(chunks), batch_size):

            batch = chunks[i:i + batch_size]

            vector_store.add_documents(batch)

            print(f"Processed {min(i + batch_size, len(chunks))}/{len(chunks)} chunks")

        print("Documents successfully added to ChromaDB!")

    else:

        print("ChromaDB already contains documents. Skipping insertion.")

    return vector_store

# Create retriever
def get_retriever(vector_store, k=4, search_type="similarity"):

    retriever = vector_store.as_retriever(
        search_type=search_type,
        search_kwargs={"k": k}
    )

    return retriever