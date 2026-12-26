from pydantic import BaseModel, Field
from typing import List


class Flashcard(BaseModel):
    question: str = Field(description="A question about the topic")
    answer: str = Field(description="The answer to the question")


class FlashcardSet(BaseModel):
    flashcards: List[Flashcard] = Field(
        description="A collection of five flashcards"
    )


class QuizQuestion(BaseModel):
    question: str = Field(description="The quiz question")

    options: List[str] = Field(
        description="Exactly four answer options"
    )

    correct_index: int = Field(
        ge=0,
        le=3,
        description="Index of the correct answer (0 to 3)"
    )

class QuizSet(BaseModel):
    questions: List[QuizQuestion] = Field(
        description="A collection of three quiz questions"
    )