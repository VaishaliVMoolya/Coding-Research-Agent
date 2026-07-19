# Coding Research Agent

## Overview

Coding Research Agent is a lightweight AI-powered command-line application that analyzes public GitHub repositories and answers natural language questions about their architecture and implementation.

Instead of simply summarizing a repository, the agent performs a sequence of tool calls to gather contextual information before generating an answer using Google's Gemini model.

The project was implemented without using agent frameworks such as LangChain, LangGraph, or CrewAI. The complete agent loop, tool orchestration, and decision flow were implemented from scratch.

---

## Features

- Reads public GitHub repositories
- Fetches repository README
- Searches repository file structure
- Retrieves relevant source files
- Uses Google Gemini for repository-aware responses
- Logs every tool invocation
- Refuses to read files larger than 100 KB
- Configurable maximum agent iterations (15)
- Interactive command-line interface

---

## Project Structure

```
Coding-Research-Agent/
│
├── tools/
│   ├── file_reader.py
│   ├── github_reader.py
│   ├── logger.py
│   └── repo_search.py
│
├── agent.py
├── llm.py
├── main.py
├── requirements.txt
├── README.md
├── RESULTS.md
├── .env
└── .gitignore
```

---

## Installation

Clone the repository.

```bash
git clone <repository-url>
cd Coding-Research-Agent
```

Create a virtual environment.

```bash
python -m venv .venv
```

Activate it.

Windows

```bash
.venv\Scripts\activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

Create a `.env` file.

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
GITHUB_TOKEN=YOUR_GITHUB_TOKEN
```

---

## Running the Project

```bash
python main.py
```

Example input:

```
Repository:
https://github.com/tiangolo/fastapi

Question:
Where are routes defined?
```

---

## Agent Workflow

The agent follows the workflow below.

```mermaid
flowchart TD

A[User Question]
B[Fetch Repository README]
C[Search Repository Files]
D[Retrieve Relevant Source Files]
E[Construct Prompt]
F[Gemini Model]
G[Generate Final Answer]

A --> B
B --> C
C --> D
D --> E
E --> F
F --> G
```

---

## Tool Description

### github_reader.py

Fetches the repository README from GitHub.

---

### repo_search.py

Retrieves the repository file tree using the GitHub REST API.

---

### file_reader.py

Reads source files while refusing files larger than 100 KB.

---

### logger.py

Logs every tool invocation with timestamps.

---

### llm.py

Communicates with the Gemini API and generates repository-aware answers.

---

### agent.py

Implements the complete agent loop by orchestrating tool execution and LLM interaction.

---

## Worked Examples

### Example 1

**Repository**

```
https://github.com/tiangolo/fastapi
```

**Question**

```
What is this project about?
```

**Result**

The agent explains that FastAPI is a high-performance Python web framework, highlighting its major features such as automatic API documentation, OpenAPI support, and Pydantic integration.

---

### Example 2

**Repository**

```
https://github.com/tiangolo/fastapi
```

**Question**

```
Where are routes defined?
```

**Result**

The agent identifies that routes are demonstrated within the repository examples using `@app.get()` and related decorators while explaining that the provided repository context determines the final response.

---

### Example 3

**Repository**

```
https://github.com/tiangolo/fastapi
```

**Question**

```
Does this repository contain tests?
```

**Result**

The agent confirms the presence of tests by identifying testing workflows and repository references before generating the final response.

---

## Technologies Used

- Python
- Google Gemini API
- GitHub REST API
- Requests
- python-dotenv

---

## Design Decisions

- No external agent frameworks were used.
- Tool execution is modular.
- Repository context is gathered before querying the LLM.
- GitHub authentication is used to avoid API rate limits.
- Tool execution is logged for traceability.

---

## Future Improvements

- Semantic code search
- Repository caching
- Multi-file relevance ranking
- Conversation memory
- Support for private repositories
- Web interface