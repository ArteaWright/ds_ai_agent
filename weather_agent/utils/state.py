"""State definition for the weather agent graph."""

from __future__ import annotations

from langchain.messages import AnyMessage
from typing_extensions import TypedDict, Annotated
import operator


class MessagesState(TypedDict):
    """State for the weather agent graph."""
    messages: Annotated[list[AnyMessage], operator.add]
    llm_calls: int

