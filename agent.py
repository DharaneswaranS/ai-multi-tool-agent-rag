from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START
from langgraph.prebuilt import ToolNode, tools_condition
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages
import os

llm = ChatGroq(
    model="qwen/qwen3-32b",
    api_key=os.environ["GROQ_API_KEY"],
)

from tools import (
    get_weather,
    get_nasa_apod,
    get_world_time,
    get_crypto_price,
)
from rag import query_vector_db


class State(TypedDict):
    messages: Annotated[list, add_messages]


tools = [
    get_weather,
    get_nasa_apod,
    get_world_time,
    get_crypto_price,
    query_vector_db,
]

llm_with_tools = llm.bind_tools(tools)


def chatbot(state: State):
    return {"messages": [llm_with_tools.invoke(state["messages"])]}


builder = StateGraph(State)
builder.add_node("chatbot", chatbot)
builder.add_node("tools", ToolNode(tools))

builder.add_edge(START, "chatbot")
builder.add_conditional_edges("chatbot", tools_condition)
builder.add_edge("tools", "chatbot")

graph = builder.compile()