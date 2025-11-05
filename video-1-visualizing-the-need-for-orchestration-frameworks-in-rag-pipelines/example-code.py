"""Illustrative code snippet for a script-based RAG pipeline."""

from typing import List

def load_documents(path: str) -> List[str]:
    """Load documents from the given path."""
    # Placeholder for document loading logic
    return []

def simple_retrieve(query: str, docs: List[str]) -> List[str]:
    """Perform a simple retrieval by returning docs containing query terms."""
    return [doc for doc in docs if query.lower() in doc.lower()]

def naive_rag_pipeline(query: str, docs: List[str]) -> str:
    """Naive RAG pipeline: retrieve docs and append them to query for LLM."""
    retrieved = simple_retrieve(query, docs)
    prompt = query + '\n'.join(retrieved)
    # Simulate LLM call
    return f"Generated answer for prompt: {prompt}"

if __name__ == "__main__":
    docs = load_documents('path/to/docs')
    answer = naive_rag_pipeline('sample query', docs)
    print(answer)
