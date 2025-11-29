# Server package
from mcp.server.fastmcp import FastMCP

# Initialize the MCP Server
mcp = FastMCP(name="PostgreSQL MCP Connection Demo")

# Import modules to register decorators
from . import tools, resources, prompts

