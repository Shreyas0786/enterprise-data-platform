import faiss
import numpy as np
import pickle
from pathlib import Path
from sentence_transformers import SentenceTransformer


class VectorStore:
    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.index = None
        self.chunks = None
        self.load_data()
    
    def load_data(self):
        """Load pre-computed embeddings and chunks"""
        data_dir = Path(__file__).parent.parent.parent / "data" / "embeddings"
        
        with open(data_dir / "chunks.pkl", "rb") as f:
            self.chunks = pickle.load(f)
        
        with open(data_dir / "embeddings.pkl", "rb") as f:
            embeddings = pickle.load(f)
        
        # Create FAISS index
        dimension = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(embeddings.astype('float32'))
        
        print(f"✅ Loaded {len(self.chunks)} chunks into vector store")
    
    def search(self, query, top_k=3):
        """Search for most relevant chunks"""
        query_embedding = self.model.encode([query])
        distances, indices = self.index.search(query_embedding.astype('float32'), top_k)
        
        results = []
        for i, idx in enumerate(indices[0]):
            results.append({
                'chunk': self.chunks[idx],
                'distance': float(distances[0][i])
            })
        
        return results


def test_search():
    """Test vector search"""
    store = VectorStore()
    
    queries = [
        "How do I fix vibration issues?",
        "What are the quality inspection requirements?",
        "Machine startup procedure"
    ]
    
    for query in queries:
        print(f"\n{'='*60}")
        print(f"Query: {query}")
        print('='*60)
        
        results = store.search(query, top_k=2)
        
        for i, result in enumerate(results, 1):
            print(f"\nResult {i} (distance: {result['distance']:.3f}):")
            print(f"Source: {result['chunk']['source']}")
            print(f"Text: {result['chunk']['text'][:200]}...")


if __name__ == "__main__":
    test_search()