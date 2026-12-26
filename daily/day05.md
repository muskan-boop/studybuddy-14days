# DAY 5: Flashcards & Quiz Generation 🧠

## 🎯 Objective
Build an AI-powered flashcard and quiz generation system using LangChain, Gemini, and Pydantic.

## 🛠️ Tasks Completed

### 1. Pydantic Schemas
Created `schemas.py` with the following models:

- **Flashcard:** Stores a question and its answer.
- **FlashcardSet:** Stores a collection of flashcards.
- **QuizQuestion:** Stores a question, four options, and the correct answer index.
- **QuizSet:** Stores a collection of quiz questions.

### 2. Flashcard Generation
Implemented `make_flashcards(topic)` in `chains.py`.

- Generates five flashcards for a given topic.
- Uses Gemini for content generation.
- Uses Pydantic structured output to maintain a consistent data format.

### 3. Quiz Generation
Implemented `make_quiz(topic)` in `chains.py`.

- Generates three multiple-choice questions.
- Each question contains four answer options.
- Stores the correct answer index between 0 and 3.

### 4. Interactive Quiz Application
Created `quiz_app.py`.

Features:
- Accepts a topic from the user.
- Generates questions dynamically using Gemini.
- Displays four options for every question.
- Checks answers automatically.
- Calculates the final score and percentage.
- Validates user input to prevent invalid entries.

## 🧰 Technologies Used

- Python
- LangChain
- Google Gemini
- Pydantic
- Structured Output Generation

## 💡 Key Learnings

1. Learned how to create structured data models using Pydantic.
2. Understood how to connect LLMs with Pydantic schemas.
3. Learned structured output generation using LangChain.
4. Built reusable AI-powered generation functions.
5. Implemented an interactive terminal-based quiz with score calculation and input validation.

## 🚀 Outcome

Successfully extended StudyBuddy with AI-powered flashcard generation and an interactive quiz system, making learning and revision more engaging.