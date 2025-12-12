from fastmcp import FastMCP
import random
import json

#create the fastmcp server instance
mcp = FastMCP("Simple Calculator Server")

#add tools
@mcp.tool
def add(a: int, b: int) -> int:
    """ ad two numbers together 
    Args: 
        a: first number
        b: second number

    Returns: 
        the sum of a  and b
    """
    return a + b

# tool: generate a random number
@mcp.tool
def random_number(min_val: int = 1, max_val: int = 100) -> int:
    """ Generate a random number within a range 
        Args:
            min_value: minimum value (default: 1)
            max_value: maximum value (default: 100)
        Returns:
            a random integer between min_val and mx_val

    """
    return random.randint(min_val, max_val)

#resource: server information
@mcp.resource("info://server")
def server_info() -> str:
    """ Get Information about this server """
    info = {
        "name": "Simple Calculator Server",
        "version": "1.0.0",
        "description": "A basic MCP Server with math tool",
        "tools": ["add", "random_number"],
        "author" : "Ashok Y"
        }
    return json.dumps(info, indent=2)

#start the server
if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)


