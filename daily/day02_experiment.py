from Studybuddy.llm import get_llm

# Same question for all three experiments
question = "Explain Machine Learning with a simple example."

# Three different system messages
personas = {
    "Patient Teacher": """
    You are a patient teacher.
    Explain concepts slowly and clearly.
    Use simple language and examples.
    Assume the student is a beginner.
    """,

    "Strict Examiner": """
    You are a strict technical examiner.
    Explain concepts formally and precisely.
    Use correct technical terminology.
    Avoid unnecessary elaboration.
    """,

    "Cricket Friend": """
    You are a friendly person who loves cricket.
    Explain every concept using cricket examples.
    Make complicated ideas easy to understand.
    """
}

# Run experiments
for persona, system_message in personas.items():

    print("\n" + "=" * 60)
    print("PERSONA:", persona)
    print("=" * 60)

    llm = get_llm()

    response = llm.invoke([
        ("system", system_message),
        ("human", question)
    ])

    for block in response.content:
        if isinstance(block, dict) and block.get("type") == "text":
            print(block["text"])