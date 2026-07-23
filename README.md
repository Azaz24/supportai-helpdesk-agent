# SupportAI Helpdesk Agent

## Overview

SupportAI Helpdesk Agent is an intelligent customer support assistant built using Python.

The project combines:

- Keyword Search
- TF-IDF Semantic Search
- Hybrid Retrieval
- OpenRouter LLM Integration
- Conversation Memory
- Human Escalation
- Interactive Command Line Interface

The chatbot answers customer questions using a predefined FAQ knowledge base while ensuring responses remain grounded in the available information.

---

## Features

- FAQ Knowledge Base
- Keyword-based Search
- TF-IDF Similarity Matching
- Hybrid Search
- OpenRouter LLM Integration
- Conversation History
- Confidence-based Response Selection
- Human Escalation
- Interactive CLI
- Session Reset

---

## Project Structure

```
supportai-helpdesk-agent/
│
├── app.py
├── agent.py
├── llm_client.py
├── demo_task2.py
├── demo_task3.py
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env (not included)
│
├── data/
│   └── faqs.py
│
└── utils/
    ├── matcher.py
    └── search.py
```

---

## Installation

Clone the repository

```bash
git clone <repository-url>
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```
OPENROUTER_API_KEY=your_api_key_here
```

Run the application

```bash
python app.py
```

---

## Example Commands

```
I forgot my password
How do I update my email?
Can I get a refund?
history
reset
escalate
quit
```

---

## Technologies Used

- Python
- Scikit-learn
- TF-IDF Vectorizer
- Cosine Similarity
- OpenRouter API
- Requests
- python-dotenv

---

## Author

Azaz Ahmed