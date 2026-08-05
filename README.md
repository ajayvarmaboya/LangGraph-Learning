# 🤖 Agentic AI Workflow with LangGraph & Retrieval-Augmented Generation (RAG)

A hands-on project demonstrating the evolution from a simple Large Language Model (LLM) application to a **state-driven Agentic AI workflow** using **LangGraph** and **Retrieval-Augmented Generation (RAG)**.

The project explores how AI agents can retrieve relevant knowledge before generating responses, improving factual accuracy and reducing hallucinations.

---

## 🚀 Features

- ✅ Direct LLM interaction using Groq-hosted models
- ✅ LangGraph StateGraph workflow orchestration
- ✅ Retrieval-Augmented Generation (RAG)
- ✅ Semantic document search
- ✅ Sentence Transformer embeddings
- ✅ FAISS vector indexing
- ✅ Context-aware response generation
- ✅ Modular graph nodes
- ✅ Typed shared state
- ✅ Human review workflow (optional)
- ✅ Conversation memory (extendable)

---

# 🛠 Tech Stack

| Category | Technology |
|----------|------------|
| Language | Python |
| Framework | LangGraph |
| LLM Framework | LangChain |
| LLM | Groq API (Llama Models) |
| Embeddings | Sentence Transformers |
| Vector Store | FAISS |
| Environment | Python Virtual Environment |
| Version Control | Git & GitHub |

---

# 📂 Project Structure

```
LangGraph-Learning/
│
├── app.py
├── graph.py
├── rag.py
├── embeddings.py
├── vector_store.py
├── documents/
│   └── sample.txt
├── requirements.txt
├── .env
└── README.md
```

---

# 📖 Workflow

The project progresses through multiple stages of AI application development.

## Phase 1 – Direct LLM

```
User
   │
   ▼
Groq LLM
   │
   ▼
Response
```

---

## Phase 2 – LangGraph Workflow

```
User
   │
   ▼
LangGraph
   │
   ▼
Generate Response Node
   │
   ▼
LLM
   │
   ▼
Response
```

---

## Phase 3 – Retrieval-Augmented Generation (RAG)

```
                Documents
                    │
                    ▼
Sentence Transformer
                    │
                    ▼
             FAISS Vector Store
                    │
                    ▼
User Question → Retrieve Context
                    │
                    ▼
             LangGraph Workflow
                    │
                    ▼
              Groq LLM
                    │
                    ▼
          Context-Grounded Answer
```

---

# 🧠 How RAG Works

1. Documents are converted into embeddings.
2. Embeddings are stored in a FAISS vector index.
3. User submits a question.
4. Similar document chunks are retrieved.
5. Retrieved context is passed to the LLM.
6. The LLM generates a grounded response using the retrieved knowledge.

---

# ⚙️ Installation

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

Windows

```bash
.venv\Scripts\activate
```

Linux/macOS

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

```
GROQ_API_KEY=your_api_key
```

---

# ▶️ Run the Project

```bash
python app.py
```

---

# 📸 Example

```
User:
What is Retrieval-Augmented Generation?

↓

Retrieved Context:
...
↓

LLM Response:
Retrieval-Augmented Generation (RAG) combines semantic retrieval with large language models to produce context-aware and grounded responses.
```

---

# 🎯 Learning Outcomes

Through this project, I learned:

- Building Agentic AI workflows
- LangGraph state management
- Designing modular graph nodes
- Semantic search using embeddings
- Vector databases with FAISS
- Prompt engineering
- Retrieval-Augmented Generation
- LLM API integration
- Context-grounded response generation
- Git-based collaborative development

---

# 🔮 Future Improvements

- Streamlit / React chat interface
- ChromaDB and Pinecone support
- PDF ingestion
- Multi-document retrieval
- Conversation memory
- Multi-agent workflow
- MCP (Model Context Protocol) integration
- Tool calling
- Source citations
- Streaming responses

---

# 🤝 Open Source

Contributions are welcome!

Feel free to fork the repository, create a feature branch, and submit a Pull Request.

---

# 📧 Contact

**Ajay Varma Boya**

GitHub: https://github.com/ajayvarmaboya

Email: ajayvarmaboya@gmail.com

LinkedIn: *(Add your LinkedIn URL here)*

---

## ⭐ If you found this project useful, consider giving it a star!
