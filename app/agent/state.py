from langgraph.graph import MessagesState  # Built-in message state

class AgentState(MessagesState):
    """Shared state for the RAG agent and its tools."""
    pass  # MessagesState already defines the messages field