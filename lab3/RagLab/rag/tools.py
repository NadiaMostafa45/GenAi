from langchain.tools import tool
from tavily import TavilyClient
from .rag import load_vector_db

_db = None

def get_db():
    global _db
    if _db is None:
        _db = load_vector_db()
    return _db


@tool
def search_local_docs(query: str) -> str:
    db = get_db()
    docs = db.similarity_search(query)
    return "\n".join([d.page_content for d in docs])


@tool
def search_online(query: str) -> str:
    client = TavilyClient()
    return str(client.search(query))