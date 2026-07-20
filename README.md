# 🤖 Enterprise AI Knowledge Assistant

An AI-powered knowledge assistant built using **Python**, **Ollama**, **RAG (Retrieval-Augmented Generation)**, **FAISS**, and **Streamlit**. The assistant can answer questions from company documents, perform calculations, and automatically search the web when the required information is not available in the local knowledge base.

---

## ✨ Features

- Local LLM using Ollama
- Retrieval-Augmented Generation (RAG)
- Multi-document support
- PDF, DOCX, TXT, CSV and Excel document indexing
- FAISS vector database
- Semantic search using Sentence Transformers
- Calculator tool
- Web search fallback using Tavily
- Conversation history
- Streamlit web interface
- Modular agent architecture

---

## 🛠️ Tech Stack

- Python
- Ollama
- Streamlit
- FAISS
- Sentence Transformers
- PyMuPDF
- Python-Docx
- Pandas
- OpenPyXL
- Tavily Search API

---

## 📂 Project Structure

```text
agent_learning/
│
├── agent/
│   ├── agent.py
│   ├── planner.py
│   ├── executor.py
│   └── responder.py
│
├── documents/
├── llm/
├── tools/
│
├── screenshots/
├── streamlit_app.py
├── app.py
├── config.py
├── logger.py
├── requirements.txt
├── .env.example
├── README.md
└── .gitignore
```

---

## 🏗️ Architecture

```text
                User
                  │
                  ▼
          Streamlit UI / CLI
                  │
                  ▼
               Agent
                  │
        ┌─────────┴─────────┐
        ▼                   ▼
     Planner           Conversation
                          History
        │
        ▼
     Executor
        │
 ┌──────┼────────────┐
 ▼      ▼            ▼
RAG  Calculator  Web Search
 │                  │
 └────────┬─────────┘
          ▼
     Response Generator
          │
          ▼
      Final Answer
```

---

## 🚀 Installation

### Clone the repository

```bash
git clone <your-github-repository-url>
cd agent_learning
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the virtual environment

Linux/macOS

```bash
source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```text
TAVILY_API_KEY=your_api_key_here
```

---

## ▶️ Run the Application

### Streamlit UI

```bash
python -m streamlit run streamlit_app.py
```

### Command Line

```bash
python app.py
```

---

## 💬 Example Questions

### Document Questions

- What is the leave policy?
- Explain the attendance policy.
- What are the office timings?

### Calculator

- Add 25 and 75
- Multiply 15 and 12

### Web Search

- Who is the CEO of Microsoft?
- Latest AI news
- What is Retrieval-Augmented Generation?

---

## 📸 Screenshots

### Home

![Home](screenshots/home.png)

### RAG Search

![RAG](screenshots/rag.png)

### Web Search

![Web Search](screenshots/web.png)

---

## 🔮 Future Improvements

- Long-term memory
- LLM-based planner
- Reflection
- Multi-step reasoning
- LangGraph integration
- Multi-agent workflows
- Authentication
- Document upload from UI

---

## 👩‍💻 Author

**Vinutha K G**

Generative AI | AI Engineering | Python | RAG | AI Agents