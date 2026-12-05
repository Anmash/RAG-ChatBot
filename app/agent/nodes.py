from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage
from app.config.settings import settings
from app.agent.tools import sum_numbers, search_knowledge_base, get_weather

llm = ChatOpenAI(model=settings.OPENAI_MODEL,temperature=settings.TEMPERATURE, api_key=settings.OPENAI_API_KEY,)
tools = [sum_numbers,search_knowledge_base,get_weather]
llm_with_tools = llm.bind_tools(tools=tools)

SYSTEM_PROMPT = """
You are an assistant with access to three tools:
1. search_knowledge_base: answer questions about company documents.
2. sum_numbers: calculate the sum of two numbers.
3. get_weather: retrieve current weather for a city.

Use the appropriate tool when needed.
For company-specific facts, use the knowledge-base tool.
For current weather, use the weather tool.
Do not invent tool results. Answer clearly using the tool output.
"""

def call_model(state):
    messages = [SystemMessage(content=SYSTEM_PROMPT)]+state["messages"]
    response = llm_with_tools.invoke(messages)
    return {"messages":[response]}