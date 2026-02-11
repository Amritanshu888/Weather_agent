## Using MCP with Claude
- For this i have to setup this MCP/ install this MCP in a json file to add the configuration.
- For this u can use the command: mcp install main.py
- Once u run this above command ur 'Weather Checker' MCP server will be installed in the Claude Desktop app.(Inside the configuration)
- Now open up ur claude, on the top left click the 3 line bar ---> file ----> Settings ----> Developer ----> There u click on "Edit Config" ----> u will have the file named "claude_desktop_config.json" ----> This is the config file, ur configuration for the MCP server 'Weather Checker' is already added in this configuration file once u executed the command: mcp install main.py
- Now we have to execute this main.py file, for this we need to write the command: uv run main.py if we have used uv for initializing a project, and we can also use the command: python main.py

## How to check whether the Weather Checker Server is added or not ??
- Open ur claude desktop, there u have a "+" icon click on it u will have 'Connectors' ----> There u will have 'Weather Checker' which will be initially enabled. Now ur claude should utilize that tool.