from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from Studybuddy.llm import get_llm
from Studybuddy.schemas import FlashcardSet, QuizSet


# Initialize the language model
llm = get_llm()

parser = StrOutputParser()


# ---------------- DAY 4: EXPLANATION CHAIN ----------------

explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a helpful and knowledgeable teacher.

        Explain the given topic according to the student's learning level.

        1. Use simple and clear language.
        2. Give relevant examples.
        3. Avoid unnecessary technical jargon.
        4. Adjust the depth according to the learning level.
        """
    ),
    (
        "human",
        "Explain {topic} for a {level} student."
    )
])

explain_chain = explain_prompt | llm | parser


# ---------------- DAY 4: STUDY CHAIN ----------------

revision_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are an expert study assistant.
        Convert the explanation into exactly three important
        revision points. Keep them short and informative.
        """
    ),
    (
        "human",
        "Convert this explanation into three revision points:\n\n{explanation}"
    )
])

study_chain = (
    {"explanation": explain_chain}
    | revision_prompt
    | llm
    | parser
)


# ---------------- DAY 5: FLASHCARD CHAIN ----------------

flashcard_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are an expert study assistant.
        Generate exactly five flashcards.
        Each flashcard must contain one question and one answer.
        Keep answers clear and concise.
        """
    ),
    (
        "human",
        "Generate five flashcards about {topic}."
    )
])

flashcard_llm = llm.with_structured_output(FlashcardSet)

flashcard_chain = flashcard_prompt | flashcard_llm


def make_flashcards(topic: str):
    return flashcard_chain.invoke({"topic": topic})


# ---------------- DAY 5: QUIZ CHAIN ----------------

quiz_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are an expert quiz creator.
        Generate exactly three multiple-choice questions.
        Each question must have four options and only one
        correct answer. Provide the correct option index from 0 to 3.
        """
    ),
    (
        "human",
        "Generate three quiz questions about {topic}."
    )
])

quiz_llm = llm.with_structured_output(QuizSet)

quiz_chain = quiz_prompt | quiz_llm


def make_quiz(topic: str):
    return quiz_chain.invoke({"topic": topic})