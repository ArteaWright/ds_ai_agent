## LangGraph Weather Agent

This project includes a LangGraph agent located in the `agent/` directory.
It follows the official LangGraph quickstart documentation
(https://docs.langchain.com/oss/python/langgraph/quickstart) and uses the
Graph API to create a weather agent that can provide weather information.

### Prerequisites
- Python 3.13+
- `uv` or `pip` for dependency management
- [Ollama](https://ollama.com) running locally with `llama3.2` pulled

### Install dependencies
```bash
uv sync
```

### Run the sample CLI entry point
```bash
uv run python main.py
```

`main.py` calls `agent.invoke_agent(...)`, which constructs the LangGraph agent
(using `ChatOllama` with `llama3.2`), queries the weather for Charlotte, NC,
and prints the final response.

### Architecture

The agent is built using LangGraph's Graph API with:
- **State**: `MessagesState` that tracks messages and LLM calls
- **Nodes**: 
  - `llm_call`: Calls the LLM to decide whether to use tools
  - `tool_node`: Executes the weather tool when needed
- **Edges**: Conditional routing based on tool calls
- **Tools**: `get_weather` tool for retrieving weather information
