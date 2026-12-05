import sqlite3
from pathlib import Path
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.sqlite import SqliteSaver
from app.agent.state import AgentState
from app.agent.nodes import call_model, tools
from langsmith import traceable

# Keep the checkpoint database inside the project
DB_PATH = Path(__file__).resolve().parents[1] / "data" / "checkpoints.sqlite"
DB_PATH.parent.mkdir(parents=True, exist_ok=True)

# Keep the connection open for the lifetime of this module
connection = sqlite3.connect(str(DB_PATH), check_same_thread=False)
checkpointer = SqliteSaver(connection)

builder = StateGraph(AgentState)
builder.add_node("assistant", call_model)
builder.add_node("tools", ToolNode(tools))
builder.add_edge(START, "assistant")
builder.add_conditional_edges("assistant",tools_condition,{"tools": "tools", END: END},)
builder.add_edge("tools", "assistant")

# Compile the graph with persistent conversation checkpoints
agent = builder.compile(checkpointer=checkpointer)

agent = builder.compile(checkpointer=checkpointer)


@traceable(name="langgraph_agent", run_type="chain")
def run_agent(messages, thread_id: str):
    return agent.invoke({"messages": messages},config={"configurable": {"thread_id": thread_id}},)
