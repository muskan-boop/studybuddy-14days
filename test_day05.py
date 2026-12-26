from Studybuddy.chains import make_flashcards, make_quiz

# Generate flashcards
print("\n===== FLASHCARDS =====")

flashcards = make_flashcards("Machine Learning")

for i, card in enumerate(flashcards.flashcards, start=1):
    print(f"\nFlashcard {i}")
    print("Question:", card.question)
    print("Answer:", card.answer)


# Generate quiz questions
print("\n===== QUIZ QUESTIONS =====")

quiz = make_quiz("Machine Learning")

for i, question in enumerate(quiz.questions, start=1):
    print(f"\nQuestion {i}: {question.question}")

    for index, option in enumerate(question.options):
        print(f"{index}. {option}")

    print("Correct Answer Index:", question.correct_index)