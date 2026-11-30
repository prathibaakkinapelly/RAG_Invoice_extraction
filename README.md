
# 🏥 Healthcare Document Q&A Assistant using RAG

A Python-based healthcare document question-answering system that retrieves relevant information from healthcare documents using:

- 📄 PDF Document Processing
- 🧠 Retrieval-Augmented Generation (RAG)
- 🔍 Semantic Search and Embeddings
- 📦 ChromaDB Vector Database
- 🤖 Large Language Models (LLMs)
- 💬 Prompt Engineering

---

## 🚀 Project Overview

This project demonstrates how to build an intelligent document question-answering system using modern AI techniques.

It allows users to upload healthcare-related documents and ask questions in natural language. The system retrieves relevant information from the documents and generates context-aware answers using an LLM.

It supports:

- 📄 Extracting text from healthcare PDF documents
- ✂️ Splitting documents into smaller text chunks
- 🧠 Creating embeddings for semantic search
- 📦 Storing document embeddings using ChromaDB
- 🔍 Retrieving relevant document context using RAG
- 🤖 Generating answers using Large Language Models
- 💬 Answering user queries based on uploaded documents

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| LangChain | RAG workflow integration |
| ChromaDB | Vector database |
| LLM | Context-aware answer generation |
| Embedding Model | Semantic representation of text |
| Streamlit | User interface |

---

## ⚙️ How It Works

1. Upload a healthcare document.
2. Extract text from the document.
3. Split the extracted text into smaller chunks.
4. Generate embeddings for each chunk.
5. Store embeddings in ChromaDB.
6. Convert the user's question into an embedding.
7. Retrieve relevant document chunks using semantic similarity.
8. Pass the retrieved context and question to the LLM.
9. Generate and display a context-grounded answer.

---

## 🏗️ System Architecture

```text
Healthcare PDF Document
          |
          v
    Text Extraction
          |
          v
      Text Chunking
          |
          v
   Embedding Generation
          |
          v
   ChromaDB Vector Store
          |
          v
     User Question
          |
          v
   Semantic Retrieval
          |
          v
 Relevant Document Context
          |
          v
          LLM
          |
          v
 Context-Grounded Answer
```

---

## 📂 Project Structure

```text
Healthcare-Document-QA/
│
├── app.py
├── requirements.txt
├── .env
├── README.md
│
├── documents/
│   └── sample_healthcare.pdf
│
└── chroma_db/
```

---

## 💻 Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd Healthcare-Document-QA
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file and configure the required LLM or embedding model settings.

```env
LLM_API_KEY=your_api_key_here
```

Do not upload API keys or confidential documents to GitHub.

### 5. Run the Application

```bash
streamlit run app.py
```

---

## 📊 Project Outcomes

- Enables natural-language querying of healthcare documents.
- Automates retrieval of relevant information from lengthy documents.
- Uses semantic search to identify contextually relevant passages.
- Generates document-grounded answers using an LLM.
- Reduces the need for manual document searching.

---

## 🔮 Future Enhancements

- Support for multiple document formats.
- Display source document references with answers.
- Improve retrieval using reranking techniques.
- Add response evaluation and retrieval accuracy metrics.
- Implement secure document management and access controls.

---

## 👩‍💻 Author

**Akkinapelly Prathibha**

- LinkedIn: [Profile](https://linkedin.com/in/prathibaakkinapelly/)
- GitHub: [GitHub Profile](https://github.com/)

---

> ⚠️ **Disclaimer:** This project is intended for educational purposes only. It does not provide medical diagnosis or treatment recommendations. Always consult qualified healthcare professionals for medical advice.
