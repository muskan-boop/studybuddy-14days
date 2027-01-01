from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from Studybuddy.kb import get_retriever
from Studybuddy.llm import get_llm


def format_docs(docs):

    formatted_docs = []

    for doc in docs:

        source = doc.metadata.get("source", "Unknown")
        page = doc.metadata.get("page", "Unavailable")

        formatted_docs.append(
            f"Source: {source}\n"
            f"Page: {page}\n"
            f"Content: {doc.page_content}"
        )

    return "\n\n".join(formatted_docs)


def rag_chain(vector_store):

    retriever = get_retriever(vector_store, k=4)

    llm = get_llm(temperature=0)

    prompt = ChatPromptTemplate.from_template(
        """
        You are StudyBuddy, an AI study assistant.

        Answer using ONLY the provided context.

        Rules:
        1. Never use outside knowledge.
        2. If the answer is unavailable, respond exactly:
           I don't know.
        3. Do not invent facts.

        Context:
        {context}

        Question:
        {question}

        Answer:
        """
    )

    def run_rag(question):

        docs = retriever.invoke(question)

        context = format_docs(docs)

        answer = (
            prompt
            | llm
            | StrOutputParser()
        ).invoke({
            "context": context,
            "question": question
        })

        return {
            "answer": answer,
            "source_docs": docs
        }

    return run_rag