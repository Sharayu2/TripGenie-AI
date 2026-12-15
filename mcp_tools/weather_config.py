
import os
from mcp import StdioServerParameters


def get_weather_server_params():

    return StdioServerParameters(
        command="npx",
        args=[
            "-y",
            "-p",
            "open-meteo-mcp-server",
            "open-meteo-mcp-server"
        ],
        env=os.environ.copy()
    )
