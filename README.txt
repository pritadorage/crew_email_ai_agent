# Email AI Agent

This project is an AI-powered email handling workflow for customer 
support and HR-related emails. It uses CrewAI agents to analyze sentiment, 
search the web, retrieve internal company knowledge from a vector database, 
and generate a professional response.

## Features

- Analyzes the emotional tone of an incoming email
- Checks whether the message should be escalated
- Searches external best-practice information for leave policies
- Retrieves relevant company policy content from a local RAG knowledge base
- Generates a polished email response using a writer agent

## Installation

### 1. Prerequisites

- Python 3.9+ recommended
- An OpenAI API key

### 2. Create environment variables

Create a file named `.env` in the project root and add your API key:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

### 3. Install dependencies

Run:

```bash
pip install -r requirements.txt
```

If you run into a LangChain splitter error, install:

```bash
pip install langchain-text-splitters
```

### 4. Build the RAG knowledge base

The project uses a PDF policy document stored under the `rag/docs` folder. Index it once before running the app:

```bash
python rag/ingest.py
```

### 5. Run the application

```bash
python main.py
```

## Project Architecture

```text
email_ai_agent/
├── main.py                  # Entry point for the workflow
├── agents/                  # CrewAI agents
│   ├── sentiment_agent.py
│   ├── search_agent.py
│   ├── rag_agent.py
│   ├── writer_agent.py
│   └── escalation_agent.py
├── tools/                   # Utility functions used by agents
│   ├── sentiment_tool.py
│   ├── search_tool.py
│   └── rag_tool.py
├── rag/                     # RAG pipeline and documents
│   ├── ingest.py
│   └── docs/
├── db/                      # Chroma vector database files
├── requirements.txt
└── README
```

## Workflow / Execution Flow

1. The app loads a sample email from `main.py`.
2. The sentiment tool analyzes the email tone.
3. A web search tool looks for recent leave-policy best practices.
4. A RAG tool searches the indexed company policy PDF using Chroma embeddings.
5. If the email is negative or urgent, an escalation note is added.
6. The CrewAI workflow coordinates agents to produce a final email response.

## Agent Roles

- `sentiment_agent`: detects emotion and urgency
- `search_agent`: gathers external policy information
- `rag_agent`: retrieves internal company knowledge
- `escalation_agent`: marks high-priority issues for human attention
- `writer_agent`: creates the final professional response

## Notes

- The RAG pipeline depends on the indexed documents in `db/`.
- If you change the policy PDF, rerun `python rag/ingest.py` to rebuild the vector store.
- The workflow is currently configured for a sample email and can be adapted to real incoming messages.
