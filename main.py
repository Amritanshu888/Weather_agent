## Converting the function as a MCP Tool
from mcp.server.fastmcp import FastMCP
# Now we need the tool that we have created
from tools.weather import get_weather
from typing import Dict, Any

mcp = FastMCP("Weather Checker")

@mcp.tool() # Now it has become ur mcp tool with the help of this MCP decorator
async def check_weather(location: str) -> Dict[str, Any]: ## We use this async keyword whenever we are using this FastMCP
    ## Specifying the docstring here
    """
    Get weather information for a specified location.
    """
    return get_weather(location)

## Now if u want to execute as a server
if __name__ == "__main__":
    mcp.run(transport="stdio")

## Now to test/check whether this tool is running or not we are using something called as MCP inspector.
# Let's say before integrating in the claude desktop i want to test whether my tool is working perfectly or not so for this i can use a tool called as MCP inspector.
# Open up ur terminal in the command write:
# mcp dev main.py
# Now if u are doing it for the first time it will ask for a permission do u want to initialize the inspector u have to give permission as 'y' that means yes and then press enter, then after that u will see that starting MCP inspector will come and it will be using some port number
# and url i.e. it is running on some localhost.
# Open that url u will be at the MCP inspector interface, there u have a connect button to connect with the MCP server, click on it to connect
# Ur MCP server will be connected. Once its connected in ur interface u will get to see a Tools button, click on it as we have created some tools
# Then click on "List Tools" ---> It will list all the tools that are created/are present in that server.
# In the list tools we will have the check_weather tool, we will select the check weather tool then on right side we can enter the location to test this tool
# Give India to test this tool.
