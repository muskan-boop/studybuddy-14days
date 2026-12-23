from Studybuddy.llm import get_llm

# Initialize Gemini
llm = get_llm()

# Send a test message
response = llm.invoke("Explain Python in two sentences.")

# Display the response
print(response.content)