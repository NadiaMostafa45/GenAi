from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from .tools import search_local_docs, search_online
from .db_tool import search_db

system_prompt = """
You are a smart AI assistant.

You can:
- search local documents
- search online
- search database

Use tools only when needed.
"""

rag_agent = create_agent(
    "gpt-4.1-mini",
    system_prompt=system_prompt,
    tools=[search_local_docs, search_online, search_db],
    checkpointer=InMemorySaver()
)