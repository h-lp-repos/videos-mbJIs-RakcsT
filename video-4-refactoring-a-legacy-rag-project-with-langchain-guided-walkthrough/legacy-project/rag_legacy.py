"""Legacy script-based RAG pipeline."""

from typing import List


def load_documents(path: str) -> List[str]:
    # Load documents from files
    docs = []
    for filename in ['doc1.txt', 'doc2.txt']:
        with open(f'sample-data/{filename}', 'r') as f:
            docs.append(f.read())
    return docs


def simple_search(query: str, docs: List[str]) -> List[str]:
    # Basic keyword-based retrieval
    return [doc for doc in docs if query.lower() in doc.lower()]


def legacy_rag(query: str):
    docs = load_documents('sample-data/')
    retrieved = simple_search(query, docs)
    # Direct LLM call placeholder
    return f"Answer to '{query}' with context: {retrieved}"

if __name__ == '__main__':
    print(legacy_rag('What is LangChain?'))
