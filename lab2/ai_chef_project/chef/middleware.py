from langchain.agents.middleware import before_agent
from langchain.messages import ToolMessage, RemoveMessage

@before_agent
def trim_messages(state, runtime):
    trimmed = [
        msg for msg in state["messages"]
        if isinstance(msg, ToolMessage) or msg.content == ""
    ]
    return {"messages": [RemoveMessage(msg.id) for msg in trimmed]}