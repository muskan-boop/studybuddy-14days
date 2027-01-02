# Day 13 – Building an AI Agent with n8n 🤖

## Project: StudyBuddy v0.3

### Objective
Built an AI Agent workflow using n8n that can understand user queries, automatically select appropriate tools, and maintain conversational context using memory.

### Technologies Used
- n8n
- Groq LLM
- GPT-OSS-20B
- Simple Memory
- Wikipedia Tool
- Calculator Tool

### Workflow Architecture

Chat Trigger → AI Agent

AI Agent connections:
- Groq Chat Model
- Simple Memory
- Wikipedia
- Calculator

### StudyBuddy AI Agent Features

1. Chat-based interaction using Chat Trigger.
2. Friendly and beginner-friendly responses.
3. Automatic tool selection.
4. Wikipedia integration for factual questions.
5. Calculator integration for mathematical calculations.
6. Conversation memory with a context window of 5.

### Test Cases

| Test | Input | Expected Result |
|---|---|---|
| 1 | I'm studying Machine Learning. | Study topic remembered |
| 2 | Who invented the World Wide Web? | Wikipedia tool execution |
| 3 | Calculate 245 × 36. | Calculator returns 8,820 |
| 4 | What subject did I mention earlier? | Recalls Machine Learning |

### Key Learnings

- Understood the architecture of AI Agents.
- Learned how AI Agents select and execute tools.
- Integrated external tools with an LLM.
- Implemented conversational memory.
- Learned the difference between traditional workflows and AI Agent workflows.

### Project Progress

StudyBuddy v0.3 successfully implemented using n8n.

### Files
- `n8n/day13-studybuddy-agent.json`
- `daily/day13.md`