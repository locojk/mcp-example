from mcp.server.fastmcp import FastMCP

mcp = FastMCP("server")

@mcp.tool()
def greeting(name: str) -> str:
    "Send a greeting"
    return f"Hi {name}"

# Use http://127.0.0.1:8000/mcp to access the server in mcp inspector
if __name__ == "__main__":
    mcp.run(transport="streamable-http")
    
