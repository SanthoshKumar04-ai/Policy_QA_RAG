import os
from dotenv import load_dotenv

# ---------------------------------------------------
# Load environment variables from .env file
# ---------------------------------------------------
load_dotenv()

# ===================================================
# 🔑 Gemini LLM Configuration
# ===================================================
# In your .env file, include:
# GEMINI_API_KEY=your_api_key_here
# GEMINI_MODEL=gemini-2.0-flash (or gemini-1.5-pro)
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")

# ===================================================
# 📂 Base Directory Setup
# ===================================================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Data folders for policies and vector storage
DATA_DIR = os.path.join(BASE_DIR, "data")
POLICY_DIR = os.path.join(DATA_DIR, "policies")   # for uploaded PDFs
VECTOR_DIR = os.path.join(DATA_DIR, "vectors")    # for FAISS + metadata

# Ensure folders exist
os.makedirs(POLICY_DIR, exist_ok=True)
os.makedirs(VECTOR_DIR, exist_ok=True)

# ===================================================
# 🧠 Embedding and Model Configuration
# ===================================================
# Default embedding model (can override in .env)
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")

# Optional: placeholder if you switch to a local model like Mistral or Llama
LLM_MODEL = os.getenv("LLM_MODEL", "mistral")

# ===================================================
# ⚙️ Retrieval and Chunking Parameters
# ===================================================
# Recommended values for medium-sized policy docs (~50 pages)
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 1000))     # Number of characters per chunk
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 200)) # Overlap between chunks
TOP_K = int(os.getenv("TOP_K", 5))                   # How many chunks to retrieve per query

# ===================================================
# ✅ Summary
# ===================================================
# POLICY_DIR:  ./data/policies     → stores uploaded policy PDFs
# VECTOR_DIR:  ./data/vectors      → stores FAISS index & metadata.pkl
# GEMINI_MODEL: gemini-2.0-flash   → change to gemini-1.5-pro for deeper reasoning
# EMBEDDING_MODEL: all-MiniLM-L6-v2 → fast & reliable for sentence embeddings
