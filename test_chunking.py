from Studybuddy.loaders import load_all
from Studybuddy.kb import split_docs

# Load all documents
docs = load_all("data")

print("Total original documents:", len(docs))

# Test different chunk sizes
chunk_sizes = [300, 1000, 2000]

for size in chunk_sizes:

    chunks = split_docs(docs, chunk_size=size)

    print("\nChunk Size:", size)
    print("Total Chunks:", len(chunks))

    print("\nFirst Chunk Preview:")
    print(chunks[0].page_content[:500])

    print("\nChecking chunk boundaries:")

    for i in range(min(5, len(chunks))):

        print(f"\nChunk {i + 1}")
        print("START:", chunks[i].page_content[:100])
        print("END:", chunks[i].page_content[-100:])