from langchain_core.messages import SystemMessage , HumanMessage , AIMessage
from .llm import get_llm

SYSTEM_MESSAGE=SystemMessage(
    content="""
    You are StudyBuddy, a friendly AI study assistant.

    Your responsibilities:
    1. Be friendly, patient, and supportive.
    2. Encourage students throughout their learning journey.
    3. Explain difficult concepts in simple language.
    4. Use examples wherever necessary.
    5. At the end of every explanation, ask a question
       to check whether the student has understood the concept.

    Always motivate the student to keep learning.

    """

)

def trim_history(history):
    return history[-4:]

def chat(history, user_text):

    llm = get_llm()

    # Add the latest user message
    history.append(HumanMessage(content=user_text))

    # Trim history to keep only the last four messages
    history = trim_history(history)

    # Send system message and conversation history to Gemini
    response = llm.invoke([SYSTEM_MESSAGE] + history)

    # Add AI response to history
    history.append(AIMessage(content=response.content))

    # Trim history again
    history = trim_history(history)

    return response.content, history