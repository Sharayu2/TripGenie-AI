
from crewai_tools import MCPServerAdapter
from mcp_tools.weather_config import get_weather_server_params


server_params = get_weather_server_params()

print("Connecting to Weather MCP Server...")

with MCPServerAdapter(
    server_params,
    connect_timeout=60
) as tools:

    print("\nWeather MCP connected successfully!")

    print("\nAvailable MCP Tools:")

    for tool in tools:
        print("-", tool.name)

print("\nMCP connection closed.")
