"""Tools for the weather agent graph."""

from langchain.tools import tool


@tool
def get_weather(location: str) -> str:
    """Get weather for a location.
    
    Args:
        location: The city and state (e.g., "Charlotte, NC")
    """
    # Simulated weather data - in production, this would call a real weather API
    return f"Weather in {location}: Partly cloudy, 75°F, humidity 65%"


# List of all tools
tools = [get_weather]

# Dictionary mapping tool names to tool instances
tools_by_name = {tool.name: tool for tool in tools}

