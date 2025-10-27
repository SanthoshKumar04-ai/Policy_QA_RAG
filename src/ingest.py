import os
import faiss
import pickle
import numpy as np
from src import config
from src.utils import extract_text_from_pdf, chunk_text, generate_embeddings


def build_vectorstore():
    """
    Ingest PDFs, extract text, chunk it, generate embeddings,
    detect table content, and build FAISS index.
    """
    all_chunks = []
    metadata = []

    print("📄 Scanning for policy PDFs...")
    pdf_files = [f for f in os.listdir(config.POLICY_DIR) if f.endswith(".pdf")]

    if not pdf_files:
        print("⚠️ No PDFs found in:", config.POLICY_DIR)
        return

    for pdf_name in pdf_files:
        pdf_path = os.path.join(config.POLICY_DIR, pdf_name)
        print(f"🔸 Processing {pdf_name} ...")

        # Extract text
        text = extract_text_from_pdf(pdf_path)
        if not text.strip():
            print(f"⚠️ No text extracted from {pdf_name}. Skipping.")
            continue

        # Chunk the text
        chunks = chunk_text(text)

        # Detect tables in chunks and tag them
        for i, chunk in enumerate(chunks):
            is_table = False
            lines = chunk.split("\n")
            for line in lines:
                if "\t" in line or (line.count("  ") >= 2):
                    is_table = True
                    break

            metadata.append({
                "pdf_name": pdf_name,
                "chunk_id": i,
                "text": chunk,
                "is_table": is_table  # new field
            })

        all_chunks.extend(chunks)

    if not all_chunks:
        print("⚠️ No chunks generated. Exiting ingestion.")
        return

    print(f"🧠 Generating embeddings for {len(all_chunks)} chunks...")
    embeddings = generate_embeddings(all_chunks)
    embeddings = np.array(embeddings).astype("float32")

    # Create FAISS index
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings)

    # Save FAISS index
    faiss_index_path = os.path.join(config.VECTOR_DIR, "policy_index.faiss")
    faiss.write_index(index, faiss_index_path)

    # Save metadata for retrieval
    metadata_path = os.path.join(config.VECTOR_DIR, "metadata.pkl")
    with open(metadata_path, "wb") as f:
        pickle.dump(metadata, f)

    print(f"✅ Ingestion complete.")
    print(f"   • FAISS index saved to: {faiss_index_path}")
    print(f"   • Metadata saved to:    {metadata_path}")


if __name__ == "__main__":
    build_vectorstore()
