"""Hands-on demo: Building a modular RAG pipeline with LangChain."""

import os
from dotenv import load_dotenv
load_dotenv()

from langchain import OpenAI, PromptTemplate, LLMChain
from langchain.embeddings import OpenAIEmbeddings
from langchain.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import FAISS
from langchain.agents import initialize_agent, AgentType, Tool

# Step 1: Set up LLM and embeddings
llm = OpenAI(temperature=0, openai_api_key=os.getenv('OPENAI_API_KEY'))
embeddings = OpenAIEmbeddings(openai_api_key=os.getenv('OPENAI_API_KEY'))

# Step 2: Create prompt template
prompt = PromptTemplate(
    input_variables=['question', 'context'],
    template='Context: {context}\nQuestion: {question}'
)

# Step 3: Build a simple chain
chain = LLMChain(llm=llm, prompt=prompt)

# Step 4: Load and split documents
loader = TextLoader('sample-data/doc1.txt')
docs = loader.load()
splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=20)
docs = splitter.split_documents(docs)

# Step 5: Create FAISS vector store
vectorstore = FAISS.from_documents(docs, embeddings)

# Step 6: Define tools for agent
tools = [
    Tool(
        name='Search',
        func=lambda q: vectorstore.similarity_search(q, k=3),
        description='Useful for searching documents.'
    )
]

# Step 7: Initialize and run agent
agent = initialize_agent(tools, llm, agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION, verbose=True)

if __name__ == '__main__':
    result = agent.run('What is LangChain?')
    print(result)
