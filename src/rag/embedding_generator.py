from sentence_transformers import SentenceTransformer
from document_processor import process_documents
import pickle
from pathlib import Path


def generate_embeddings():
    """Generate embeddings for all document chunks"""
    
    print("Loading embedding model (this may take a minute)...")
    model = SentenceTransformer('all-MiniLM-L6-v2')
    
    print("Processing documents...")
    chunks = process_documents()
    
    print("Generating embeddings...")
    texts = [chunk['text'] for chunk in chunks]
    embeddings = model.encode(texts, show_progress_bar=True)
    
    # Save chunks and embeddings
    output_dir = Path(__file__).parent.parent.parent / "data" / "embeddings"
    output_dir.mkdir(parents=True, exist_ok=True)
    
    with open(output_dir / "chunks.pkl", "wb") as f:
        pickle.dump(chunks, f)
    
    with open(output_dir / "embeddings.pkl", "wb") as f:
        pickle.dump(embeddings, f)
    
    print(f"✅ Generated embeddings for {len(chunks)} chunks")
    print(f"✅ Embedding dimension: {embeddings.shape[1]}")
    print(f"✅ Saved to {output_dir}")


if __name__ == "__main__":
    generate_embeddings()