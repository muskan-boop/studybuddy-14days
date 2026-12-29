from langchain_community.document_loaders import (
    PyPDFLoader,
    WebBaseLoader,
    TextLoader
)
from Studybuddy.chains import (
    summarise_chain,
    summarise_documents_map_reduce
)

# 1. Load PDF
pdf_loader = PyPDFLoader("data/machine_learning_guide.pdf")
pdf_docs = pdf_loader.load()

# 2. Load Website
web_loader = WebBaseLoader(
    web_path="https://developers.google.com/machine-learning/crash-course"
)
web_docs = web_loader.load()

# 3. Load Text File
text_loader = TextLoader(
    "data/ml_notes.txt",
    encoding="utf-8"
)
text_docs = text_loader.load()


# Display document counts
print("\n========== DOCUMENT COUNTS ==========")
print("PDF Documents:", len(pdf_docs))
print("Website Documents:", len(web_docs))
print("Text Documents:", len(text_docs))


# Display metadata
print("\n========== DOCUMENT METADATA ==========")

for name, docs in [
    ("PDF", pdf_docs),
    ("WEBSITE", web_docs),
    ("TEXT", text_docs)
]:
    print(f"\n--- {name} ---")

    if docs:
        print("First Document Metadata:")
        print(docs[0].metadata)

# ==========================================
# STUFF SUMMARISATION - WEBSITE
# ==========================================

print("\n========== STUFF SUMMARISATION ==========")

website_content = "\n\n".join(
    doc.page_content for doc in web_docs
)

stuff_summary = summarise_chain.invoke({
    "context": website_content[:12000]
})

print("\nWebsite Summary:\n")
print(stuff_summary)


# ==========================================
# MAP-REDUCE SUMMARISATION - PDF
# ==========================================

print("\n========== MAP-REDUCE SUMMARISATION ==========")

# Testing with only the first 3 PDF pages
pdf_sample = pdf_docs[:3]

map_reduce_summary = summarise_documents_map_reduce(pdf_sample)

print("\nPDF Summary:\n")
print(map_reduce_summary)