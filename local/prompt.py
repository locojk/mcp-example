from mcp.server.fastmcp import FastMCP

mcp = FastMCP("prompt")

@mcp.prompt()
def get_prompt(topic: str) -> str:
    """
    Gets the prompt for the given input.
    
    Args:
        topic: The topic to get a prompt for.
        
    Returns:
        A string containing the prompt.
    """
    
    return f"Do a detailed research on the topic: {topic}"


@mcp.prompt()
def write_detailed_report(topic: str, number_of_paragraphs: int) -> str:
    """
    Writes a detailed report on the given topic.
    
    Args:
        topic: The topic to write a report on.
        number_of_pages: The number of paragraphs to write the report on.
    Returns:
        A string containing the report.
    """
    
    prompt = """
    Create a concise research report on the history of {topic}.
    The report should contain 3 sections: INTRODUCTION, MAIN, and CONCLUSION.
    The MAIN section should be {number_of_paragraphs} paragraphs long.
    Include a timeline of key events.
    The conclusion should be in bullet points format.
    """

    prompt = prompt.format(topic=topic, number_of_paragraphs=number_of_paragraphs)

    return prompt

if __name__ == "__main__":
    mcp.run()