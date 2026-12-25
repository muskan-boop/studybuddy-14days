import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

# Load environment variables from .env
load_dotenv()


def get_llm(temperature=0, model_size="large",provider=None):

    # Read the selected provider
    provider = (provider or os.getenv("LLM_PROVIDER", "groq")).lower().strip()

    # If provider is Groq
    if provider == "groq":

        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError("Groq API key not found!")

        # Select large or small Groq model
        if model_size == "large":
            model_name = os.getenv("GROQ_LARGE_MODEL")
        elif model_size == "small":
            model_name = os.getenv("GROQ_SMALL_MODEL")
        else:
            raise ValueError("model_size must be 'large' or 'small'")

        if not model_name:
            raise ValueError("Groq model name not found!")

        llm = ChatGroq(
            model=model_name,
            api_key=api_key,
            temperature=temperature
        )

        return llm

    # If provider is Ollama
    elif provider == "ollama":

        model_name = os.getenv("OLLAMA_MODEL")

        if not model_name:
            raise ValueError("Ollama model name not found!")

        llm = ChatOllama(
            model=model_name,
            temperature=temperature
        )

        return llm

    else:
        raise ValueError(
            "Invalid LLM_PROVIDER! Choose 'groq' or 'ollama'."
        )