import time
from dotenv import load_dotenv

from Studybuddy.llm import get_llm

# Load environment variables
load_dotenv()

# Three common prompts for all models
prompts = [
    "Explain the difference between Artificial Intelligence, Machine Learning and Deep Learning with one real-life example of each.",

    "A student studies for 2 hours every day for 7 days. How many hours does the student study in total? Explain your calculation step by step.",

    "Write a Python function to check whether a number is prime. Explain the logic step by step."
]
# Define the models to compare
models = {
    "Large Groq": ("groq", "large"),
    "Small Groq": ("groq", "small"),
    "Local Ollama": ("ollama", "large")
}
# Compare all models
for model_name, (provider, model_size) in models.items():

    print("\n" + "=" * 60)
    print(f"Testing: {model_name}")
    print("=" * 60)

    # Initialize the selected model
    llm = get_llm(provider=provider, model_size=model_size)

    # Test all three prompts
    for i, prompt in enumerate(prompts, start=1):

        print(f"\nPrompt {i}: {prompt}")

        # Start measuring time
        start_time = time.perf_counter()

        # Get the model's response
        response = llm.invoke(prompt)

        # Stop measuring time
        end_time = time.perf_counter()

        # Calculate response time
        elapsed_time = end_time - start_time

        print("\nResponse:")
        print(response.content)

        print(f"\nResponse Time: {elapsed_time:.2f} seconds")
        print("-" * 60)