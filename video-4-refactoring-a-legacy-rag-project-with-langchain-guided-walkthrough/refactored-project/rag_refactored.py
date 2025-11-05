"""Refactored RAG pipeline using LangChain abstractions."""

import os
from dotenv import load_dotenv
load_dotenv()

from langchain import OpenAI, PromptTemplate, LLMChain
from langchain.embeddings import OpenAIEmbeddings
from langchain.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import FAISS
from langchain.agents import initialize_agent, AgentType, Tool

# Set up environment
llm = OpenAI(temperature=0, openai_api_key=os.getenv('OPENAI_API_KEY'))
embeddings = OpenAIEmbeddings(openai_api_key=os.getenv('OPENAI_API_KEY'))

# PromptTemplate extraction
prompt = PromptTemplate(
    input_variables=['question', 'context'],
    template='Context: {context}\nQuestion: {question}'
)

# Chain composition
chain = LLMChain(llm=llm, prompt=prompt)

# Index modularization
loader = TextLoader('sample-data/doc1.txt')
docs = loader.load()
splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=20)
docs = splitter.split_documents(docs)
vectorstore = FAISS.from_documents(docs, embeddings)

# Agent integration
tools = [
    Tool(
        name='Search',
        func=lambda q: vectorstore.similarity_search(q, k=3),
        description='Useful for searching documents.'
    )
]
agent = initialize_agent(tools, llm, agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION, verbose=True)

if __name__ == '__main__':
    result = agent.run('What is LangChain?')
    print(result)
