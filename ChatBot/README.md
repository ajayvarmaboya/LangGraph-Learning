# 🤖 Agentic AI Workflow with LangGraph

> A hands-on implementation of Agentic AI workflows using LangGraph, Retrieval-Augmented Generation (RAG), semantic search, and LLM orchestration.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![LangGraph](https://img.shields.io/badge/LangGraph-Agent%20Framework-green)
![LangChain](https://img.shields.io/badge/LangChain-Framework-success)
![License](https://img.shields.io/badge/License-MIT-orange)

---

## 📖 Overview

This repository documents my journey of learning and building **Agentic AI applications** using **LangGraph**.

The project starts from a simple LLM invocation and progressively evolves into a **state-driven Retrieval-Augmented Generation (RAG) pipeline** capable of retrieving relevant knowledge before generating grounded responses.

It demonstrates how modern AI applications can be built using graph-based orchestration instead of traditional linear chains.

---

# 🚀 Features

- ✅ LangGraph StateGraph workflows
- ✅ Retrieval-Augmented Generation (RAG)
- ✅ Semantic Search
- ✅ FAISS Vector Store
- ✅ Sentence Transformer Embeddings
- ✅ Typed Shared State
- ✅ Modular AI Workflow Design
- ✅ Groq LLM Integration
- ✅ Human-in-the-loop Workflow
- ✅ Extensible Agent Architecture

---

# 🛠 Tech Stack

| Category | Technology |
|----------|------------|
| Language | Python |
| AI Framework | LangGraph |
| LLM Framework | LangChain |
| LLM Provider | Groq |
| Embeddings | Sentence Transformers |
| Vector Store | FAISS |
| Version Control | Git & GitHub |

---

# 🧠 Architecture

```text
                 User Query
                      │
                      ▼
              LangGraph StateGraph
                      │
      ┌───────────────┴───────────────┐
      │                               │
Retrieve Context               Direct Prompt
      │                               │
      ▼                               ▼
 FAISS Vector Store             Groq LLM
      │                               │
      └───────────────┬───────────────┘
                      ▼
             Context-aware Response
```

---

# 📂 Repository Structure

```
LangGraph-Learning
│
├── 01_Basic_LLM/
├── 02_LangGraph/
├── 03_RAG/
├── documents/
├── requirements.txt
├── .env.example
└── README.md
```

---

# ⚙️ Getting Started

Clone the repository

```bash
git clone https://github.com/ajayvarmaboya/LangGraph-Learning.git
```

Move into the project

```bash
cd LangGraph-Learning
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate it

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file.

```text
GROQ_API_KEY=your_api_key
```

---

# ▶️ Running the Project

```bash
python app.py
```

---

# 📚 What I Learned

Through this project I explored:

- LangGraph StateGraph
- Graph-based Agent Orchestration
- Retrieval-Augmented Generation
- Embedding Models
- Vector Search
- Prompt Engineering
- Shared State Management
- LLM API Integration
- Modular AI Architecture

---

# 📈 Future Enhancements

- PDF document ingestion
- ChromaDB integration
- Pinecone support
- Multi-agent workflows
- MCP (Model Context Protocol)
- Streaming chat interface
- React frontend
- Memory persistence
- Source citation support

---

# 🌟 Open Source Contribution

Alongside this project, I contributed to **OpenWork**, an open-source Agentic AI platform.

### Merged Pull Request

🔗 https://github.com/different-ai/openwork/pull/327

Contribution:
- Improved Host Mode documentation
- Clarified server architecture
- Fixed README inconsistencies

---

# 👨‍💻 About Me

**Ajay Varma Boya**

📧 ajayvarmaboya@gmail.com

💻 GitHub: https://github.com/ajayvarmaboya

---

## ⭐ If you found this project useful, consider giving it a star!
