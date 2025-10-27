# src/rag_pipeline.py

import os
import pickle
import faiss
import numpy as np

from src import config
from src.utils import generate_embeddings
from src.llm_client import query_gemini


# ===================================================
# Load FAISS Index & Metadata Once
# ===================================================
faiss_index_path = os.path.join(config.VECTOR_DIR, "policy_index.faiss")
metadata_path = os.path.join(config.VECTOR_DIR, "metadata.pkl")

if not os.path.exists(faiss_index_path) or not os.path.exists(metadata_path):
    raise FileNotFoundError(
        "❌ FAISS index or metadata not found. Run 'python -m src.ingest' first."
    )

index = faiss.read_index(faiss_index_path)
with open(metadata_path, "rb") as f:
    metadata = pickle.load(f)


# ===================================================
# Retrieval Function
# ===================================================
def retrieve_context(query: str, top_k: int = config.TOP_K) -> list[str]:
    """
    Retrieve top-k relevant chunks from FAISS.
    Enhances query for semantic retrieval and numeric/table hints.
    """
    enhanced_query = f"Insurance policy question, may involve numeric values or tables: {query}"

    query_embedding = generate_embeddings([enhanced_query])
    query_embedding = np.array(query_embedding).astype("float32")

    distances, indices = index.search(query_embedding, top_k)

    retrieved_chunks = [
        metadata[i]["text"] for i in indices[0] if 0 <= i < len(metadata)
    ]

    return retrieved_chunks


# ===================================================
# RAG Pipeline (Unified Answer)
# ===================================================
def answer_query(query: str) -> str:
    """
    RAG Flow:
    1️⃣ Retrieve context from FAISS
    2️⃣ Build a prompt with table-aware instructions
    3️⃣ Query Gemini for a single, context-grounded answer
    """
    context_chunks = retrieve_context(query)
    context_text = (
        "\n\n---\n\n".join(context_chunks)
        if context_chunks
        else "No relevant chunks found in the policy documents."
    )

    prompt = f"""
You are **Agent Garp**, an intelligent Insurance Policy Q&A assistant.

Instructions:
- Use the policy document context below to answer the user’s question clearly and concisely.
- The context may include **tables, numeric data, or contact details**.
- If the context doesn’t contain a direct answer, use your **insurance domain knowledge** to provide the most accurate and helpful response.
- Always merge both context-based and domain insights into a **single well-written answer** (no separation or step labels).

Context (may contain tables or numeric data):
{context_text}

User Question:
{query}

Final Answer:
"""

    return query_gemini(prompt)
