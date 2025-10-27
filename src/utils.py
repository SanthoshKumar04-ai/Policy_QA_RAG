# src/utils.py

import os
import re
from typing import List
import PyPDF2
from sentence_transformers import SentenceTransformer
from src import config


# ---------------------------------------------------
# Load embedding model once (cached for performance)
# ---------------------------------------------------
_embedding_model = SentenceTransformer(config.EMBEDDING_MODEL)


# ---------------------------------------------------
# PDF Text Extraction (with Table-Aware Cleaning)
# ---------------------------------------------------
def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Extracts text from a PDF file using PyPDF2 and formats simple tables into readable rows.
    
    Enhancements:
    - Retains structure by keeping double line breaks between sections.
    - Cleans repeated headers/footers.
    - Converts table-like lines (multi-space/tab-separated) into comma-separated lines.
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")

    text = ""
    with open(pdf_path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for i, page in enumerate(reader.pages):
            page_text = page.extract_text() or ""
            lines = page_text.split("\n")

            processed_lines = []
            for line in lines:
                line = line.strip()

                # Skip noise like "Page 2 of 10" or repeating headers
                if re.search(r"Page\s+\d+|policy\s+document", line, re.IGNORECASE):
                    continue

                # Handle simple tables: detect multiple spaces/tabs
                if "\t" in line or line.count("  ") >= 2:
                    columns = [c.strip() for c in re.split(r"\s{2,}|\t", line) if c.strip()]
                    processed_lines.append(", ".join(columns))
                else:
                    processed_lines.append(line)

            text += "\n".join(processed_lines) + "\n\n"

    return text.strip()


# ---------------------------------------------------
# Smart Text Chunking (Paragraph + Section-Aware)
# ---------------------------------------------------
def chunk_text(
    text: str,
    chunk_size: int = config.CHUNK_SIZE,
    overlap: int = config.CHUNK_OVERLAP
) -> List[str]:
    """
    Splits text into overlapping chunks for better retrieval accuracy.

    Improvements:
    - Keeps section headings and paragraphs together.
    - Uses overlap to preserve context continuity.
    - Avoids breaking mid-table or mid-section.
    """
    # Split text into paragraphs or sections
    paragraphs = [p.strip() for p in re.split(r"\n{2,}", text) if p.strip()]
    chunks = []
    current_chunk = ""

    for para in paragraphs:
        # Keep adding until chunk size limit is hit
        if len(current_chunk) + len(para) + 2 <= chunk_size:
            current_chunk += para + "\n\n"
        else:
            chunks.append(current_chunk.strip())
            current_chunk = para + "\n\n"

    if current_chunk:
        chunks.append(current_chunk.strip())

    # Add overlap
    final_chunks = []
    for i, chunk in enumerate(chunks):
        if i > 0:
            prev = chunks[i - 1]
            overlap_text = prev[-overlap:]
            chunk = overlap_text + " " + chunk
        final_chunks.append(chunk)

    return final_chunks


# ---------------------------------------------------
# Embedding Generation
# ---------------------------------------------------
def generate_embeddings(chunks: List[str]) -> List[List[float]]:
    """
    Converts text chunks into vector embeddings using Sentence Transformers.
    
    Notes:
    - Returns list of float lists for FAISS compatibility.
    - Handles empty chunk lists gracefully.
    """
    if not chunks:
        return []

    embeddings = _embedding_model.encode(
        chunks,
        show_progress_bar=True,
        convert_to_numpy=True,
        normalize_embeddings=True  # improves FAISS retrieval quality
    )

    return embeddings.tolist()
