from Studybuddy.chains import make_quiz
# Ask the user for a topic
topic = input("Enter a topic for your quiz: ")

# Generate quiz questions
quiz = make_quiz(topic)

# Initialize score
score = 0

# Display quiz questions
print("\n===== STUDYBUDDY QUIZ =====")

for i, question in enumerate(quiz.questions, start=1):

    print(f"\nQuestion {i}: {question.question}")

    # Display four options
    for index, option in enumerate(question.options):
        print(f"{index}. {option}")

    # Accept user's answer
    while True:
        try:
            answer = int(input("Enter your answer (0-3): "))

            if 0 <= answer <= 3:
                break
            else:
                print("Please enter a number between 0 and 3.")

        except ValueError:
            print("Invalid input! Please enter a number.")

    # Check the answer
    if answer == question.correct_index:
        print("Correct Answer! 🎉")
        score += 1
    else:
        print("Incorrect Answer! ❌")
        print("Correct option:", question.options[question.correct_index])

    # Display final score
print("\n===== QUIZ COMPLETED =====")

print(f"Your Final Score: {score}/{len(quiz.questions)}")

percentage = (score / len(quiz.questions)) * 100

print(f"Percentage: {percentage:.2f}%")