
# 🧠 Insurance Policy Q&A Agent (RAG-based Retrieval System)

## 📝 Description
This project is an **AI-powered Insurance Policy Question-Answering Agent** built using **Retrieval-Augmented Generation (RAG)**.
It allows users to upload multiple insurance policy PDF documents (e.g., Health, Auto, Life policies) and ask natural language questions.

The system:
- Extracts and chunks text from PDFs
- Embeds chunks using **Sentence Transformers**
- Indexes them with **FAISS** for fast semantic retrieval
- Combines relevant context with an **LLM (Gemini)** to generate grounded, accurate answers

---

## 🏗️ Project Architecture
```
PDFs → Text Extraction → Chunking → Embedding → FAISS Vector DB
          ↑                                      ↓
     utils.py                            rag_pipeline.py → Gemini → Final Answer
```

---

## 📁 Project Structure
```
src/
 ├── config.py           # Configuration (paths, model, chunk size)
 ├── utils.py            # PDF text extraction, chunking, embedding generation
 ├── ingest.py           # Builds FAISS index and metadata
 ├── rag_pipeline.py     # Retrieval + Answer generation (RAG pipeline)
 ├── llm_client.py       # Gemini API integration
 └── __init__.py

data/
 └── policies/           # Folder containing policy PDFs

vectorstore/
 ├── policy_index.faiss  # FAISS index file
 └── metadata.pkl        # Metadata with chunk and source info
```

---

## ⚙️ Installation
```bash
# 1️⃣ Clone the repository
git clone https://github.com/yourusername/insurance-rag-agent.git
cd insurance-rag-agent

# 2️⃣ Create virtual environment
python -m venv venv
venv\Scripts\activate  # (Windows)
# or
source venv/bin/activate  # (Mac/Linux)

# 3️⃣ Install dependencies
pip install -r requirements.txt
```

---

## 🧩 Configuration
Edit `src/config.py` to set:
```python
POLICY_DIR = "data/policies"
VECTOR_DIR = "vectorstore"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 100
TOP_K = 5
```

---

## 🚀 How to Run

### 1️⃣ Ingest PDF Policies
Run this command once to index your policy documents:
```bash
python -m src.ingest
```
It will:
- Extract text from all PDFs in `data/policies/`
- Chunk and embed them
- Build and save FAISS index + metadata

### 2️⃣ Ask Questions (RAG Inference)
```bash
python -m src.rag_pipeline
```
Or call the function in a script:
```python
from src.rag_pipeline import answer_query
print(answer_query("What is the maximum health coverage?"))
```

---

## 🧠 How It Works
1. **Text Extraction:** Converts PDFs into clean text using PyPDF2.
2. **Chunking:** Breaks large text into overlapping chunks for better retrieval.
3. **Embedding:** Converts each chunk into vector form using Sentence Transformers.
4. **Vector Store (FAISS):** Stores embeddings for fast similarity search.
5. **Retrieval:** Finds top relevant chunks for a user query.
6. **LLM Integration:** Sends retrieved context + query to Gemini for a factual answer.

---

## 🧰 Technologies Used
- 🐍 **Python 3.10+**
- 🤖 **Sentence Transformers**
- 🧩 **FAISS (Facebook AI Similarity Search)**
- 📄 **PyPDF2**
- 🌐 **Gemini API (for LLM responses)**
- ⚙️ **RAG Architecture**

---

## 📘 Example Query
**Input:**
> What is the claim settlement process under the Health Secure Plan?

**Output:**
> The Health Secure Plan covers claim settlements through a cashless or reimbursement process. The insured must notify within 48 hours of hospitalization and submit supporting documents as per policy terms.

---

## ⚠️ Common Issues
| Issue | Cause | Fix |
|-------|--------|-----|
| ❌ "FAISS index not found" | `ingest.py` not run | Run `python -m src.ingest` |
| ⚠️ "No text extracted" | Scanned (image-only) PDFs | Use OCR-based extraction (e.g., PyMuPDF or pdfplumber) |
| 🧠 Poor retrieval | Chunk size too large/small | Adjust `CHUNK_SIZE` and `OVERLAP` in `config.py` |
| 🔠 Wrong policy | Old FAISS index loaded | Re-run `ingest.py` after adding/removing PDFs |

---

## 🧮 Future Enhancements
- 🧾 OCR support for scanned PDFs
- 🧠 Use multilingual embedding models
- 💬 Streamlit UI for chat-like Q&A
- 🗂️ Policy-specific retrieval toggle

---

## 👨‍💻 Author
**Santhosh Kumar Narayan**  
Automation & AI Engineer | Data + AI Enthusiast  
💼 _Developed as part of an intelligent document retrieval and Q&A system project._
