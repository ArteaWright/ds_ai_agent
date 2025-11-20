"""Node functions for the weather agent graph."""

from __future__ import annotations

from langchain.messages import SystemMessage, ToolMessage
from langchain_ollama import ChatOllama
from typing import Literal
from langgraph.graph import END

from .state import MessagesState
from .tools import tools, tools_by_name


# Initialize Llama 3.2 via Ollama
model = ChatOllama(
    model="llama3.2",
    base_url="http://localhost:11434",
    temperature=0.7
)

# Augment the LLM with tools
model_with_tools = model.bind_tools(tools)


def llm_call(state: dict):
    """LLM decides whether to call a tool or not"""
    return {
        "messages": [
            model_with_tools.invoke(
                [
                    SystemMessage(
                        content="You are a helpful assistant that provides weather information."
                    )
                ]
                + state["messages"]
            )
        ],
        "llm_calls": state.get('llm_calls', 0) + 1
    }


def tool_node(state: dict):
    """Performs the tool call"""
    result = []
    for tool_call in state["messages"][-1].tool_calls:
        tool = tools_by_name[tool_call["name"]]
        observation = tool.invoke(tool_call["args"])
        result.append(ToolMessage(content=observation, tool_call_id=tool_call["id"]))
    return {"messages": result}


def should_continue(state: MessagesState) -> Literal["tool_node", END]:
    """Decide if we should continue the loop or stop based upon whether the LLM made a tool call"""
    messages = state["messages"]
    last_message = messages[-1]
    
    # If the LLM makes a tool call, then perform an action
    if last_message.tool_calls:
        return "tool_node"
    
    # Otherwise, we stop (reply to the user)
    return END

