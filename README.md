<<<<<<< HEAD
# BYOA Agent - AI Research Assistant

## Project Overview

This project implements a custom single-purpose AI Agent for the BYOA (Bring Your Own Agent) experiment.

The agent is designed as an AI Research Assistant that can:

1. Read and summarize local PDF documents
2. Search real-time information from the web
3. Combine multiple external sources
4. Generate comparative research summaries

The system relies on external tools and function calling instead of only the LLM’s internal knowledge.

---

## Features

### Tool 1: PDF Reader
- Extracts text from local PDF files
- Supports document summarization

### Tool 2: Web Search
- Searches real-time information online
- Uses DuckDuckGo Search API

### Multi-tool Orchestration
The agent can:
- Read PDF documents
- Search online information
- Combine multiple external contexts
- Produce integrated analysis

---

## Technologies Used

- Python
- OpenAI-compatible API
- Qwen2.5-7B-Instruct
- Function Calling
- PyPDF2
- DDGS (DuckDuckGo Search)

---

## Project Structure

```text
byoa-agent/
│
├── main.py
├── prompts.py
├── tools.py
├── requirements.txt
├── .env
├── README.md
│
└── data/
    └── sample.pdf
=======
# byoa-agent
BYOA AI Research Assistant using Function Calling and Tool Orchestration
>>>>>>> 38ff0c4593158fb961b78b5627846dd757dbe051
