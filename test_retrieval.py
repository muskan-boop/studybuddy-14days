from Studybuddy.loaders import load_all
from Studybuddy.kb import split_docs, build_index, get_retriever
# Load documents
docs = load_all("data")

print(f"Total documents loaded: {len(docs)}")

# Split documents into chunks
chunks = split_docs(docs)

print(f"Total chunks created: {len(chunks)}")

vector_store=build_index(chunks)
print("Total chunks stored:" , vector_store._collection.count())

# Create retriever
retriever = get_retriever(vector_store, k=2)

# Ask a question
question = "What is supervised learning?"

# Test k=2
retriever_2 = get_retriever(vector_store, k=2)

results_2 = retriever_2.invoke(question)

print("\n========== RESULTS FOR K=2 ==========")

for i, doc in enumerate(results_2):

    print(f"\nResult {i+1}")
    print("Content:", doc.page_content[:300])
    print("Source:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page_label"))


# Test k=6
retriever_6 = get_retriever(vector_store, k=6)

results_6 = retriever_6.invoke(question)

print("\n========== RESULTS FOR K=6 ==========")

for i, doc in enumerate(results_6):

    print(f"\nResult {i+1}")
    print("Content:", doc.page_content[:300])
    print("Source:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page_label"))

# Retrieve relevant chunks
results = retriever.invoke(question)

# Display results
for i, doc in enumerate(results):

    print(f"\nResult {i+1}")
    print("Content:", doc.page_content)
    print("Metadata:", doc.metadata)

question = "What is machine learning?"

# Normal similarity search
similarity_retriever = get_retriever(
    vector_store,
    k=4,
    search_type="similarity"
)

similarity_results = similarity_retriever.invoke(question)

print("\n========== SIMILARITY SEARCH ==========")

for i, doc in enumerate(similarity_results):

    print(f"\nResult {i+1}")
    print("Content:", doc.page_content[:300])
    print("Page:", doc.metadata.get("page_label"))


# MMR search
mmr_retriever = vector_store.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k": 4,
        "fetch_k": 10,
        "lambda_mult": 0.5
    }
)

mmr_results = mmr_retriever.invoke(question)

print("\n========== MMR SEARCH ==========")

for i, doc in enumerate(mmr_results):

    print(f"\nResult {i+1}")
    print("Content:", doc.page_content[:300])
    print("Page:", doc.metadata.get("page_label"))