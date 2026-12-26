from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from Studybuddy.llm import get_llm


# Initialize the language model
llm = get_llm()

# Prompt template for explaining topics
explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a helpful and knowledgeable teacher.

        Explain the given topic according to the student's learning level.

        Follow these instructions:
        1. Use simple and clear language.
        2. Give relevant examples.
        3. Avoid unnecessary technical jargon.
        4. Adjust the depth of explanation according to the level.
        5. Make the explanation easy to understand.

        Learning levels:
        - School: Explain using very simple language and everyday examples.
        - College: Include technical concepts and practical examples.
        - Professional: Provide in-depth explanations and industry applications.
        """
    ),
    (
        "human",
        "Explain the topic {topic} for a {level} student."
    )
])

# Convert model responses into strings
parser = StrOutputParser()

# Create the explanation chain
explain_chain = explain_prompt | llm | parser

# Prompt template for generating revision points
revision_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are an expert study assistant.

        Your task is to convert the given explanation into
        exactly three important revision points.

        Follow these instructions:
        1. Generate exactly three points.
        2. Focus on the most important concepts.
        3. Keep each point short and informative.
        4. Use simple language.
        5. Make the points useful for quick exam revision.
        """
    ),
    (
        "human",
        "Convert the following explanation into three revision points:\n\n{explanation}"
    )
])

from langchain_core.runnables import RunnablePassthrough

# Create a two-step study workflow
study_chain = (
    {"explanation": explain_chain}
    | revision_prompt
    | llm
    | parser
)