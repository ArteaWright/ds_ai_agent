"""Code for constructing the weather agent graph."""

from __future__ import annotations

from langchain.messages import HumanMessage
from langgraph.graph import StateGraph, START, END

from .utils.state import MessagesState
from .utils.nodes import llm_call, tool_node, should_continue


def build_agent():
    """Build and return the compiled agent."""
    # Build workflow
    agent_builder = StateGraph(MessagesState)
    
    # Add nodes
    agent_builder.add_node("llm_call", llm_call)
    agent_builder.add_node("tool_node", tool_node)
    
    # Add edges to connect nodes
    agent_builder.add_edge(START, "llm_call")
    agent_builder.add_conditional_edges(
        "llm_call",
        should_continue,
        ["tool_node", END]
    )
    agent_builder.add_edge("tool_node", "llm_call")
    
    # Compile the agent
    agent = agent_builder.compile()
    return agent


# Create the agent instance
agent = build_agent()


def invoke_agent(user_message: str) -> str:
    """Invoke the agent with a user message and return the final response"""
    messages = [HumanMessage(content=user_message)]
    result = agent.invoke({"messages": messages, "llm_calls": 0})
    return result["messages"][-1].content


# Invoke the agent to get weather for Charlotte, NC
if __name__ == "__main__":
    result = invoke_agent("What's the weather in Charlotte, NC?")
    print(result)

