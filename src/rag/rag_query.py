from vector_store import VectorStore


class RAGSystem:
    def __init__(self):
        self.vector_store = VectorStore()
    
    def query(self, question, top_k=2):
        """Query the RAG system and return answer with sources"""
        
        # Retrieve relevant chunks
        results = self.vector_store.search(question, top_k=top_k)
        
        # Extract context
        context_parts = []
        sources = []
        
        for result in results:
            context_parts.append(result['chunk']['text'])
            sources.append(result['chunk']['source'])
        
        context = "\n\n".join(context_parts)
        
        # Generate response (without LLM - just return context)
        response = {
            'question': question,
            'context': context,
            'sources': list(set(sources)),
            'chunks_used': len(results)
        }
        
        return response
    
    def format_response(self, response):
        """Format response for display"""
        print("\n" + "="*70)
        print(f"QUESTION: {response['question']}")
        print("="*70)
        print("\nRELEVANT INFORMATION:\n")
        print(response['context'])
        print("\n" + "-"*70)
        print(f"Sources: {', '.join(response['sources'])}")
        print("="*70 + "\n")


def interactive_mode():
    """Interactive query interface"""
    rag = RAGSystem()
    
    print("\n🤖 RAG System Ready - Engineering Documentation Assistant")
    print("Type 'quit' to exit\n")
    
    while True:
        question = input("Ask a question: ").strip()
        
        if question.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break
        
        if not question:
            continue
        
        response = rag.query(question)
        rag.format_response(response)


if __name__ == "__main__":
    interactive_mode()