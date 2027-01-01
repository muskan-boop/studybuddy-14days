# Day 11 – Introduction to n8n 🚀

## Overview
Today, I explored n8n, a workflow automation platform, and built my first AI-powered automation workflow for StudyBuddy.

Instead of writing the entire workflow in Python, I used a visual, node-based approach to connect an API with an LLM.

## Workflow Built

Manual Trigger → HTTP Request → Edit Fields → Basic LLM Chain

### 1. Manual Trigger
A trigger starts a workflow. Manual Trigger allows us to execute the workflow whenever we want by clicking the Execute Workflow button.

### 2. HTTP Request
Used an HTTP GET request to fetch Machine Learning information from the Wikipedia API.

The API returned information in JSON format.

### 3. Edit Fields
Used Edit Fields to select only the required information from the API response.

Extracted:
- title
- extract

Used n8n expressions:

`{{ $json.title }}`

`{{ $json.extract }}`

### 4. Basic LLM Chain
Connected the Groq Chat Model using my Groq credentials.

Created a prompt instructing the AI to generate exactly three beginner-friendly learning points from the Wikipedia information.

## Key Concepts Learned

**Triggers:** Events that initiate a workflow.

**Nodes:** Individual components that perform specific tasks in a workflow.

**JSON Items:** Structured data passed between nodes, containing information in key-value format.

**Expressions:** Dynamic instructions used to access and transform data from previous nodes. For example, `{{ $json.title }}` retrieves the title from the incoming JSON data.

## Python vs n8n

In Python, I previously built prompt chains using code and LangChain. In n8n, I connected the same types of components visually using nodes, making workflow orchestration easier to understand.

## Outcome

Successfully built and executed my first AI-powered n8n workflow that fetches Wikipedia information and converts it into three educational bullet points using Groq.

## What I Learned

- Introduction to visual workflow automation.
- Working with external APIs.
- Passing JSON data between nodes.
- Using dynamic expressions.
- Connecting an LLM to an automated workflow.