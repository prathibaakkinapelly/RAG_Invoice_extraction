# 📄 RAG Invoice Extraction System

A Python-based invoice processing system that extracts structured information from PDF invoices using:

- 🔍 PDF Text Extraction
- 🧠 Retrieval-Augmented Generation (RAG)
- 📦 FAISS Vector Database
- 🤖 Local LLM (Phi-2)
- 📊 Regex-based Structured Extraction

---

## 🚀 Project Overview

This project demonstrates how to build an intelligent invoice extraction system using modern AI techniques.

It supports:

✔ Extracting invoice text from PDF  
✔ Creating embeddings using Sentence Transformers  
✔ Storing vectors using FAISS  
✔ Querying invoice using RAG  
✔ Extracting structured invoice data (JSON format)  
✔ Fast and deterministic extraction using Regex  

---

## 🏗️ Project Architecture

Invoice PDF
↓
PDF Text Extraction (PyPDFLoader)
↓
Text Chunking
↓
Embeddings (all-MiniLM-L6-v2)
↓
FAISS Vector Store
↓
Retriever
↓
Local LLM (Phi-2)
↓
Answer / Structured JSON Output


---

## 📂 Project Structure

RAG_Invoice_extraction/
│
├── extract_text.py # Extract text from invoice PDF
├── build_vector_db.py # Create FAISS vector index
├── query_invoice.py # Query invoice using RAG
├── extract_invoice_regex.py # Structured extraction using regex
├── extract_invoice_json.py # LLM-based JSON extraction
├── requirements.txt
├── README.md



---

## 🛠️ Technologies Used

- Python 3.12
- LangChain
- FAISS
- Sentence Transformers
- Hugging Face Transformers
- PyPDF
- Regex

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/RAG_Invoice_extraction.git
cd RAG_Invoice_extraction


python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt


📌 Usage
1️⃣ Extract Text from Invoice
python extract_text.py

2️⃣ Build Vector Database
python build_vector_db.py

3️⃣ Query Invoice using RAG
python query_invoice.py

4️⃣ Extract Structured Data (Recommended)
python extract_invoice_regex.py

📊 Sample Extracted Output
{
  "vendor_name": "Bioplex",
  "invoice_number": "BPXINV-00550",
  "invoice_date": "23.05.2021",
  "subtotal": 5964.50,
  "sales_tax": 596.45,
  "shipping_and_handling": 50.00,
  "total_due": 6610.95
}

🎯 Key Learnings

Implemented Retrieval-Augmented Generation (RAG)

Understood embedding models and vector databases

Handled real-world dependency and API issues

Compared LLM-based vs deterministic extraction

Optimized structured document parsing
