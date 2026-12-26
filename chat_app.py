from Studybuddy.chat import chat

def main():

    history = []

    print("\n===== STUDYBUDDY CHAT =====")
    print("Type 'exit' to end the conversation.\n")

    while True:

        user_text = input("You: ")

        if user_text.lower() == "exit":
            print("StudyBuddy: Happy learning! Goodbye! 👋")
            break

        reply, history = chat(history, user_text)

        print(f"\nStudyBuddy: {reply}\n")


if __name__ == "__main__":
    main()