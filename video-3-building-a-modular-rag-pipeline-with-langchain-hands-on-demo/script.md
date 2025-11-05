# Script: Building a Modular RAG Pipeline with LangChain — Hands-On Demo

1. Set up Python environment and install LangChain.
2. Instantiate an LLM client using OpenAI API keys.
3. Create a PromptTemplate for retrieval queries.
4. Build a Chain combining the LLM and Prompt for multi-step processing.
5. Add a vector Index (e.g., FAISS) for document retrieval.
6. Integrate an Agent enabling dynamic tool usage (search, calculator).
7. Assemble the complete RAG pipeline: retrieval → prompt → LLM → agent.
8. Test the pipeline with a sample query and observe the output.
9. Briefly explain component interchangeability and extensibility.

**Verification Checkpoints:**
- If your pipeline returns relevant answers to queries, your setup works.
- If code clearly separates components modularly, you followed best practices.
