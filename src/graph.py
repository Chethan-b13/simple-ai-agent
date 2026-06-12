from typing import TypedDict, Annotated

from langgraph.graph import (
    StateGraph,
    START,
    END
)
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver
from langgraph.prebuilt import ToolNode, tools_condition

from langchain_ollama import ChatOllama

from tools import tools

# -------- LLM -----------

llm = ChatOllama(
    model="llama3.1",
    temperature=0
)

llm_with_tools = llm.bind_tools(tools)


# -------- STATE --------------
class AgentState(TypedDict):

    messages: Annotated[list, add_messages]
    error_count: int
    last_error: str

# -------- NODES -------------

def chatbot_node(state: AgentState):

    response = llm_with_tools.invoke(state["messages"])

    return {
        "messages": [response]
    }

# -----------------------------
# GRAPH
# -----------------------------

graph_builder = StateGraph(AgentState)

# Add nodes
graph_builder.add_node(
    "chatbot",
    chatbot_node
)

graph_builder.add_node(
    "tools",
    ToolNode(tools)
)

# Add edges
graph_builder.add_edge(
    START,
    "chatbot"
)

# Conditional routing
graph_builder.add_conditional_edges(
    "chatbot",
    tools_condition
)

# Loop back after tools
graph_builder.add_edge(
    "tools",
    "chatbot"
)

# memory 
memory = MemorySaver()
config = {
    "configurable": {
        "thread_id": "chat_1"
    }
}

# Compile graph
graph = graph_builder.compile(checkpointer=memory)