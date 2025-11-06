from mcp.server.fastmcp import FastMCP

mcp = FastMCP("loca_file_system")

@mcp.tool()
async def add_notes_to_file(content: str) -> str:
    """
    Appends the given content to the local .txt file.
    
    Args:
        content: The content to append to the file.
        
    Returns:
        A success message.
    """
    
    file_name = "notes.txt"
    
    try:
        with open(file_name, "a", encoding="utf-8") as f:
            f.write(content + "\n")
        return f"Content added to {file_name} successfully."
    except Exception as e:
        return f"Error adding content to {file_name}: {e}"
    
@mcp.tool()
def read_nodes() -> str:
    """
    Reads the contents of the local .txt file.
    
    Returns:
        The contents of the file.
    """
    
    file_name = "notes.txt"
    
    try:
        with open(file_name, "r", encoding="utf-8") as f:
            notes = f.read()
        return notes if notes else "No notes found "
    except FileNotFoundError:
        return "No notes file found"
    except Exception as e:
        return f"Error reading {file_name}: {e}"
    