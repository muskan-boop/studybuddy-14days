# DAY 4 – Building Chains in LangChain 🚀

## 🎯 Objective

Built two reusable LangChain components, `explain_chain` and `study_chain`, to create an AI-powered study assistant that explains topics and generates revision points.

## 🛠️ What I Built

### 1. explain_chain

Created an explanation chain using `ChatPromptTemplate`, Gemini LLM and `StrOutputParser`.

It accepts:
- Topic
- Learning level (School, College or Professional)

It generates explanations according to the selected learning level.

### 2. study_chain

Created a two-step workflow that:

1. Takes a topic and learning level.
2. Generates a detailed explanation using `explain_chain`.
3. Passes the explanation to a revision prompt.
4. Generates exactly three important revision points.

## 🧠 Concepts Learned

- Prompt Templates
- ChatPromptTemplate
- StrOutputParser
- LangChain Expression Language (LCEL)
- Chain composition using the `|` operator
- `.invoke()` for single-input execution
- `.batch()` for multiple-input execution
- Multi-step AI workflows

## 🧪 Practical Implementation

Tested the workflow on three topics:

1. Python
2. SQL
3. Machine Learning

Used `.batch()` to process all three topics and generate three revision points for each.

## 🔍 Workflow vs Agent

A workflow follows predefined steps to complete a task, whereas an agent dynamically decides which actions or tools to use based on the situation.

## 📁 Files Created

- `studybuddy/chains.py`
- `daily/day04.md`

## 💡 Key Takeaway

Learned how to combine multiple LangChain components into a reusable two-step workflow and automate study assistance using prompt templates and batch processing.