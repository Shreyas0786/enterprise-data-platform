import sys
from pathlib import Path

# Add utils to path
utils_path = Path(__file__).parent.parent / 'utils'
sys.path.insert(0, str(utils_path))


def load_documents():
    """Load all text documents from documents folder"""
    docs_dir = Path(__file__).parent.parent.parent / "data" / "documents"
    documents = []
    
    for file_path in docs_dir.glob("*.txt"):
        content = file_path.read_text()
        documents.append({
            'filename': file_path.name,
            'content': content
        })
    
    print(f"✅ Loaded {len(documents)} documents")
    return documents


def chunk_text(text, chunk_size=500, overlap=50):
    """Split text into overlapping chunks"""
    words = text.split()
    chunks = []
    
    for i in range(0, len(words), chunk_size - overlap):
        chunk = ' '.join(words[i:i + chunk_size])
        if chunk:
            chunks.append(chunk)
    
    return chunks


def process_documents():
    """Load and chunk all documents"""
    documents = load_documents()
    
    all_chunks = []
    for doc in documents:
        chunks = chunk_text(doc['content'])
        
        for i, chunk in enumerate(chunks):
            all_chunks.append({
                'source': doc['filename'],
                'chunk_id': f"{doc['filename']}_chunk_{i}",
                'text': chunk
            })
    
    print(f"✅ Created {len(all_chunks)} chunks")
    return all_chunks


if __name__ == "__main__":
    chunks = process_documents()
    print(f"\nSample chunk:")
    print(f"Source: {chunks[0]['source']}")
    print(f"Text preview: {chunks[0]['text'][:200]}...")