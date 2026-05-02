from django.http import JsonResponse
from langchain.messages import HumanMessage
from .agent import rag_agent
from .db_tool import init_db

_db_ready = False

def ensure_db():
    global _db_ready
    if not _db_ready:
        init_db()
        _db_ready = True


def ask_agent(request):
    ensure_db()

    query = request.GET.get("q", "")

    res = rag_agent.invoke({
        "messages": [HumanMessage(content=query)]
    })

    return JsonResponse({
        "response": str(res["messages"][-1].content)
    })