# SmartQA-AI

A high-performance, production-ready **FastAPI** backend delivering a secure and robust **Retrieval-Augmented Generation (RAG)** pipeline. This system parses unstructured corporate documentation, generates semantic embeddings, stores them locally using **ChromaDB**, and assembles relevant context for Large Language Model (LLM) interactions without exposing sensitive enterprise data to external vector databases.

---

## 🚀 Core Architectural Features

### ⚡ Asynchronous API Architecture

Built entirely with **FastAPI** for high-performance asynchronous request handling, automatic validation through **Pydantic**, and instant OpenAPI/Swagger documentation generation.

### 🔒 Isolated Vector Database

Uses **ChromaDB** running locally to ensure sensitive document data remains within controlled infrastructure. No external vector storage is required.

### 🎯 Optimized Semantic Retrieval

Implements intelligent chunking strategies, configurable overlap parameters, and context-aware prompt assembly designed to improve retrieval accuracy and reduce hallucinations.

### 📄 Document Processing Pipeline

Supports ingestion of corporate knowledge bases, technical manuals, PDFs, and text files with automated extraction, cleaning, chunking, and indexing.

### 🛡️ Security-First Design

Environment-based configuration management, strict input validation, CORS protection, and secure API key handling.

---

## 🛠️ Tech Stack

### Backend

* Python 3.10+
* FastAPI
* Uvicorn

### AI & Retrieval

* LangChain
* LlamaIndex
* OpenAI API
* Custom RAG Pipelines

### Vector Database

* ChromaDB
* NumPy

### Security & Validation

* Pydantic V2
* Python-Dotenv
* CORS Middleware

---

## 📂 Project Structure

```text
SmartQA-AI/
│
├── app/
│   ├── main.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   └── security.py
│   │
│   ├── services/
│   │   ├── rag_engine.py
│   │   └── database.py
│   │
│   └── models/
│
├── data/
├── chroma_db/
├── requirements.txt
├── .gitignore
├── .env.example
└── README.md
```

### Structure Overview

| Path            | Description                                |
| --------------- | ------------------------------------------ |
| `main.py`       | FastAPI application entry point            |
| `config.py`     | Environment configuration and settings     |
| `security.py`   | Security middleware and validation logic   |
| `rag_engine.py` | Retrieval and response generation pipeline |
| `database.py`   | ChromaDB operations and document indexing  |
| `models/`       | Pydantic request and response schemas      |
| `data/`         | Document storage directory                 |
| `chroma_db/`    | Local vector database persistence          |

---


## ⚙️ Installation & Setup

### 1️⃣ Create a Virtual Environment

```bash
python -m venv venv
```

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

---

### 2️⃣ Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

### 3️⃣ Configure Environment Variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_api_key_here
CHROMA_DB_PATH=./chroma_db
PORT=8000
```

---

### 4️⃣ Run the Application

```bash
uvicorn app.main:app --reload
```

Server will be available at:

```text
http://127.0.0.1:8000
```

Interactive API Documentation:

```text
http://127.0.0.1:8000/docs
```

---

## 📡 API Endpoints

### Upload Documents

```http
POST /api/v1/documents/upload
```

**Content-Type**

```text
multipart/form-data
```

**Purpose**

* Upload PDF or TXT documents
* Extract text
* Generate embeddings
* Store vectors in ChromaDB

---

### Query Knowledge Base

```http
POST /api/v1/query
```

**Request**

```json
{
  "query": "What is the company password policy?"
}
```

**Purpose**

* Retrieve relevant document chunks
* Build contextual prompts
* Generate AI responses

---

### Health Check

```http
GET /api/v1/health
```

**Purpose**

Returns application and vector database status.

---

## 🔄 RAG Workflow

```text
Document Upload
        │
        ▼
Text Extraction
        │
        ▼
Chunking Strategy
        │
        ▼
Embedding Generation
        │
        ▼
ChromaDB Storage
        │
        ▼
User Query
        │
        ▼
Similarity Search
        │
        ▼
Context Assembly
        │
        ▼
LLM Response Generation
```

---

## 🎯 Use Cases

* Enterprise Knowledge Bases
* Internal Documentation Search
* Customer Support Automation
* Compliance Document Analysis
* Technical Documentation Retrieval
* Secure Internal AI Assistants

---

## 📈 Future Improvements

* Multi-user Authentication
* Role-Based Access Control (RBAC)
* Redis Caching Layer
* Streaming Responses
* Docker Deployment
* Kubernetes Support
* Multi-Vector Database Support

---

## 📜 License

Distributed under the **MIT License**.

Feel free to use, modify, and distribute this project in accordance with the license terms.

---

## 👨‍💻 Author

**Chirag Prajapati**

Backend Developer | FastAPI | AI Systems | RAG Architect | Cybersecurity Enthusiast

Building secure, scalable, and privacy-focused AI applications.
