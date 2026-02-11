- One tool being used: MCP inspector
- So here in the project it will try to fetch the real time weather information from any kind of locations.

- Here we will create this project as an MCP, here we will be using LLM to decide whether it has to use that tool or not.
- We will be using custom tools to fetch any kinds of information given locations.
- We will be building our own custom MCP, we will be introducing another tool MCP inspector to test our MCP tool.

- Here for MCP client and host i will be using Claude Desktop, u can even use Cursor IDE.

## Project with UV
- uv init ---> To initialize the uv project
- uv venv ---> To create a virtual environment(Activation command will appear after u create the virtual environment)
- source .venv/Scripts/activate  ----> This is the command to activate the virtual environment

## Things to be added:
- uv add "mcp[cli]" --> Installing MCP cli, bcoz with the help of MCP package u will be creating our custom tool and will make it as a MCP server.
- U can also write the packages to be installed inside the requirements.txt 
- And then install using the command: uv add -r requirements.txt

## Note:
- Here as MCP Host and Client i will be using Claude Desktop