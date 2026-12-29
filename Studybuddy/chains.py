from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from Studybuddy.llm import get_llm
from Studybuddy.schemas import FlashcardSet, QuizQuestion , QuizSet

# Initialize the language model
llm = get_llm()

# Prompt template for explaining topics
explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a helpful and knowledgeable teacher.

        Explain the given topic according to the student's learning level.

        Follow these instructions:
        1. Use simple and clear language.
        2. Give relevant examples.
        3. Avoid unnecessary technical jargon.
        4. Adjust the depth of explanation according to the level.
        5. Make the explanation easy to understand.

        Learning levels:
        - School: Explain using very simple language and everyday examples.
        - College: Include technical concepts and practical examples.
        - Professional: Provide in-depth explanations and industry applications.
        """
    ),
    (
        "human",
        "Explain the topic {topic} for a {level} student."
    )
])

# Convert model responses into strings
parser = StrOutputParser()

# Create the explanation chain
explain_chain = explain_prompt | llm | parser

# Prompt template for generating revision points
revision_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are an expert study assistant.

        Your task is to convert the given explanation into
        exactly three important revision points.

        Follow these instructions:
        1. Generate exactly three points.
        2. Focus on the most important concepts.
        3. Keep each point short and informative.
        4. Use simple language.
        5. Make the points useful for quick exam revision.
        """
    ),
    (
        "human",
        "Convert the following explanation into three revision points:\n\n{explanation}"
    )
])

from langchain_core.runnables import RunnablePassthrough

# Create a two-step study workflow
study_chain = (
    {"explanation": explain_chain}
    | revision_prompt
    | llm
    | parser
)


# Prompt template for generating flashcards
flashcard_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are an expert study assistant.

        Your task is to generate exactly five flashcards
        about the given topic.

        Follow these instructions:
        1. Generate exactly five flashcards.
        2. Each flashcard must contain one question and one answer.
        3. Questions should cover important concepts.
        4. Answers should be clear and concise.
        5. Use simple and student-friendly language.
        """
    ),
    (
        "human",
        "Generate five flashcards about {topic}."
    )
])

# Create structured output for flashcards
flashcard_llm = llm.with_structured_output(FlashcardSet)

# Create the flashcard generation chain
flashcard_chain = flashcard_prompt | flashcard_llm

# Function to generate flashcards
def make_flashcards(topic: str):
    return flashcard_chain.invoke({"topic": topic})

# Prompt template for generating quiz questions
quiz_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are an expert quiz creator.

        Your task is to generate exactly three multiple-choice
        questions about the given topic.

        Follow these instructions:
        1. Generate exactly three questions.
        2. Each question must have exactly four options.
        3. Only one option should be correct.
        4. Provide the correct option index between 0 and 3.
        5. Questions should test conceptual understanding.
        6. Avoid repeating questions.
        """
    ),
    (
        "human",
        "Generate three quiz questions about {topic}."
    )
])

# Create structured output for quiz questions
quiz_llm = llm.with_structured_output(QuizSet)

# Create the quiz generation chain
quiz_chain = quiz_prompt | quiz_llm

# Function to generate quiz questions
def make_quiz(topic: str):
    return quiz_chain.invoke({"topic": topic})

# ==========================================
# DOCUMENT SUMMARISATION CHAIN
# ==========================================

# Prompt template for summarising documents
summarise_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are an expert study assistant.

        Your task is to summarise the provided document.

        Follow these instructions:
        1. Identify the most important concepts.
        2. Use simple and clear language.
        3. Preserve important technical information.
        4. Organise the summary using headings and bullet points.
        5. Do not invent information that is not present
           in the document.
        6. Make the summary useful for student revision.
        """
    ),
    (
        "human",
        "Summarise the following document:\n\n{context}"
    )
])

# Create the summarisation chain
summarise_chain = summarise_prompt | llm | parser

# ==========================================
# MAP-REDUCE DOCUMENT SUMMARISATION
# ==========================================

from langchain_text_splitters import RecursiveCharacterTextSplitter


def summarise_documents_map_reduce(documents):
    # Step 1: Split documents into smaller chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=4000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(documents)

    # Step 2: Summarise each chunk (Map)
    map_summaries = []

    for chunk in chunks:
        summary = summarise_chain.invoke({
            "context": chunk.page_content
        })
        map_summaries.append(summary)

    # Step 3: Combine summaries (Reduce)
    combined_summaries = "\n\n".join(map_summaries)

    final_summary = summarise_chain.invoke({
        "context": combined_summaries
    })

    return final_summary