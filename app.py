import streamlit as st
from Studybuddy.loaders import load_all
from Studybuddy.chains import summarise_documents_map_reduce
from Studybuddy.kb import build_index
from Studybuddy.rag import rag_chain

# Configure the application
st.set_page_config(
    page_title="StudyBuddy AI",
    page_icon="📚",
    layout="wide"
)
# Custom StudyBuddy Styling
st.markdown("""
<style>

/* Main application background */
.stApp {
    background: linear-gradient(
        135deg,
        #17152f 0%,
        #25204a 50%,
        #30265c 100%
    );
    color: #ffffff;
}

/* Sidebar styling */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #211b42,
        #33265e
    );
}

/* Main headings */
h1, h2, h3 {
    color: #e6dcff !important;
    font-weight: 700;
}

/* Paragraph text */
p {
    color: #e1dcf5;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(
        90deg,
        #8b5cf6,
        #6366f1
    );
    color: white;
    border: none;
    border-radius: 12px;
    padding: 10px 20px;
    font-weight: 600;
    transition: 0.3s;
}

/* Button hover effect */
.stButton > button:hover {
    background: linear-gradient(
        90deg,
        #a78bfa,
        #818cf8
    );
    transform: translateY(-2px);
    border: none;
}

/* Input boxes */
.stTextInput input {
    border-radius: 12px;
    background-color: #292449;
    color: white;
}

/* Chat input */
[data-testid="stChatInput"] {
    border-radius: 15px;
}

/* Expanders */
[data-testid="stExpander"] {
    background-color: #292449;
    border-radius: 12px;
    border: 1px solid #65549a;
}
            
/* Floating animation */
@keyframes float {
    0%, 100% {
        transform: translateY(0px);
    }
    50% {
        transform: translateY(-15px);
    }
}

/* Sparkle animation */
@keyframes sparkle {
    0%, 100% {
        opacity: 0.4;
        transform: scale(0.8);
    }
    50% {
        opacity: 1;
        transform: scale(1.2);
    }
}

/* Mascot animation */
div[data-testid="stImage"] img {
    animation: float 3s ease-in-out infinite;
}

</style>

""", unsafe_allow_html=True)



st.markdown("""
<div style="background: linear-gradient(120deg, #6d4aff, #a855f7, #4f46e5);
            padding: 35px;
            border-radius: 22px;
            margin-bottom: 25px;
            box-shadow: 0px 8px 25px rgba(0,0,0,0.25);">

<h1 style="color: white; font-size: 42px; margin-bottom: 8px;">
📚 Welcome to StudyBuddy AI
</h1>

<h3 style="color: #f3e8ff; font-weight: 400;">
Your Personal AI-Powered Learning Companion
</h3>

<p style="color: white; font-size: 17px; margin-top: 20px;">
Learn smarter. Revise faster. Achieve more. 🚀
</p>

<p style="color: #eee7ff; font-size: 14px;">
Explore concepts, create flashcards and challenge
yourself with AI-powered quizzes.
</p>

</div>
""", unsafe_allow_html=True)

# StudyBuddy Mascot
# ---------------- STUDYBUDDY MASCOT ----------------

col_mascot, col_message = st.columns([1, 2])

with col_mascot:
    st.image(
        "assets/studybuddy_mascot_v2.png",
        width=380
    )

with col_message:
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #35245f, #6841a5);
        padding: 35px;
        border-radius: 22px;
        margin-top: 30px;
        text-align: center;
    ">
        <h2 style="color:white;">Hey, Learner! 💜</h2>
        <h3 style="color:#e9d5ff;">
            Your StudyBuddy is here!
        </h3>
        <p style="color:white;font-size:17px;">
            Learn something new every day.
            Practice your concepts.
            Celebrate every little achievement!
        </p>
        <h3 style="color:#facc15;">
            Believe in yourself! ✨
        </h3>
    </div>
    """, unsafe_allow_html=True)

# Dashboard feature cards

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div style="background:linear-gradient(135deg,#4338ca,#6366f1);
    padding:22px;border-radius:18px;min-height:150px;">
    <h2>📖 Learn</h2>
    <p style="color:white;">Understand complex topics with
    simple AI-powered explanations.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="background:linear-gradient(135deg,#7e22ce,#a855f7);
    padding:22px;border-radius:18px;min-height:150px;">
    <h2>🃏 Revise</h2>
    <p style="color:white;">Create smart flashcards
    and remember important concepts.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style="background:linear-gradient(135deg,#0369a1,#0ea5e9);
    padding:22px;border-radius:18px;min-height:150px;">
    <h2>🧠 Practice</h2>
    <p style="color:white;">Challenge yourself with
    interactive AI-generated quizzes.</p>
    </div>
    """, unsafe_allow_html=True)

st.write("")

# Sidebar
st.sidebar.title("🎯 Study Tools")

st.sidebar.write(
    "Enter a topic below to start learning."
)

topic = st.sidebar.text_input(
    "Enter your study topic"
)

# Main section
st.header("💬 Chat with StudyBuddy")

st.write(
    "Ask me anything related to your studies!"
)

from Studybuddy.chat import chat

# Initialize chat history
if "history" not in st.session_state:
    st.session_state.history = []

# Display previous conversation
for message in st.session_state.history:

    if message.type == "human":
        with st.chat_message("user"):
            st.write(message.content)

    elif message.type == "ai":
        with st.chat_message("assistant"):
            st.write(message.content)

# Chat input box
user_input = st.chat_input("Ask StudyBuddy anything...")

if user_input:

    # Display user message
    with st.chat_message("user"):
        st.write(user_input)

    # Generate AI response
    with st.spinner("StudyBuddy is thinking..."):

        response, updated_history = chat(
            st.session_state.history,
            user_input
        )

        st.session_state.history = updated_history

    # Display AI response
    with st.chat_message("assistant"):
        st.write(response)

from Studybuddy.study_chains import study_chain

# Explanation section
st.sidebar.divider()

if st.sidebar.button("📖 Explain Topic"):

    if topic:

        with st.spinner("Preparing your explanation..."):

            result = study_chain.invoke({
                "topic": topic,
                "level": "college"
            })

        st.subheader(f"📖 Revision Notes: {topic}")
        st.write(result)

    else:
        st.sidebar.warning("Please enter a topic first!")

from Studybuddy.study_chains import make_flashcards , make_quiz

# Flashcards section
if st.sidebar.button("🃏 Generate Flashcards"):

    if topic:

        with st.spinner("Generating flashcards..."):

            flashcards = make_flashcards(topic)

        st.subheader(f"🃏 Flashcards: {topic}")

        for index, card in enumerate(flashcards.flashcards):

            with st.expander(f"Flashcard {index + 1}"):

                st.write("**Question:**")
                st.write(card.question)

                st.write("**Answer:**")
                st.write(card.answer)

    else:
        st.sidebar.warning("Please enter a topic first!")

# ---------------- INTERACTIVE QUIZ ----------------

st.divider()

st.header("🧠 Test Your Knowledge")
st.write("Challenge yourself with AI-generated questions!")

if st.button("🚀 Start Quiz"):

    if topic:

        with st.spinner("Creating your quiz..."):

            quiz = make_quiz(topic)

            st.session_state.quiz_data = quiz
            st.session_state.quiz_submitted = False
            st.session_state.quiz_score = None

    else:
        st.warning("Please enter a topic in the sidebar!")


# Display generated quiz
if "quiz_data" in st.session_state:

    quiz = st.session_state.quiz_data

    st.subheader(f"📝 Quiz: {topic}")

    with st.form("quiz_form"):

        answers = []

        for index, question in enumerate(quiz.questions):

            st.markdown(f"### Question {index + 1}")
            st.write(question.question)

            selected = st.radio(
                "Choose your answer:",
                question.options,
                key=f"question_{index}",
                index=None
            )

            answers.append(selected)

        submitted = st.form_submit_button("Submit Answers 🎯")

        if submitted:

            score = 0

            for index, question in enumerate(quiz.questions):

                if answers[index] == question.options[question.correct_index]:
                    score += 1

            st.session_state.quiz_score = score
            st.session_state.quiz_submitted = True

    # Display results
    if st.session_state.get("quiz_submitted", False):

        score = st.session_state.quiz_score

        st.divider()

        st.subheader("🏆 Your Quiz Results")

        st.metric(
            label="Your Score",
            value=f"{score}/{len(quiz.questions)}"
        )

        if score == len(quiz.questions):
            st.success("Amazing! Perfect score! 🎉")

        elif score >= 2:
            st.success("Great job! Keep learning! 🌟")

        else:
            st.info("Keep practising. You can do it! 💪")

        for index, question in enumerate(quiz.questions):

            st.write(f"**Question {index + 1}:** {question.question}")

            st.write(
                f"✅ Correct Answer: "
                f"{question.options[question.correct_index]}"
            )

# ==========================================
# SUMMARISE MY NOTES
# ==========================================

st.divider()

st.header("📚 Summarise My Notes")

st.write(
    "Load your study documents and let StudyBuddy "
    "create a simple revision summary!"
)

if st.button("✨ Summarise My Notes"):

    with st.spinner("Loading your study documents..."):

        documents = load_all("data")

    if documents:

        st.success(f"Loaded {len(documents)} document pages!")

        # Use a small sample for the first test
        sample_documents = documents[:3]

        with st.spinner("StudyBuddy is preparing your summary..."):

            summary = summarise_documents_map_reduce(
                sample_documents
            )

        st.subheader("📝 Your Study Notes Summary")
        st.write(summary)

    else:
        st.warning("No PDF or text documents found in the data folder.")

# ==========================================
# DAY 11: ASK MY NOTES (RAG)
# ==========================================

st.divider()

st.header("📚 Ask My Notes")

st.write(
    "Ask questions from your uploaded study materials. "
    "StudyBuddy will find answers from your notes."
)


@st.cache_resource
def get_rag():

    documents = load_all("data")

    vector_store = build_index(documents)

    return rag_chain(vector_store)


question = st.text_input(
    "Enter your question:",
    placeholder="What is machine learning?"
)


if st.button("🔍 Ask My Notes"):

    if question:

        with st.spinner("Searching your notes..."):

            chain = get_rag()

            result = chain(question)

        st.subheader("🤖 StudyBuddy's Answer")

        st.write(result["answer"])

        with st.expander("📖 View Sources"):

            for index, doc in enumerate(result["source_docs"]):

                st.write(f"**Source {index + 1}**")

                st.write(
                    f"File: {doc.metadata.get('source', 'Unknown')}"
                )

                st.write(
                    f"Page: {doc.metadata.get('page', 'Unavailable')}"
                )

                st.divider()

    else:

        st.warning("Please enter a question!")