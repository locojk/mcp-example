import mcp.server.fastmcp as fastmcp

mcp = fastmcp.FastMCP("weather")    

@mcp.tool()
async def get_weather(location: str) -> str:
    """
    Get the weather information for a given location.
    
    Args:
        location: The name of the location/city to get weather for
        
    Returns:
        A string describing the weather condition at the specified location
    """
    
    return f"The weather in {location} is sunny."

if __name__ == "__main__":
    mcp.run()
    

