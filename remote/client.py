import asyncio
import logging
from typing import Iterable

from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client


SERVER_URL = "http://127.0.0.1:8000/mcp"

logger = logging.getLogger(__name__)


def _extract_text_segments(content: Iterable[object]) -> list[str]:
    """Return plain text fragments from an MCP tool response."""
    texts: list[str] = []
    for item in content:
        text = getattr(item, "text", None)
        if isinstance(text, str):
            texts.append(text)
    return texts


async def run_client() -> None:
    logger.info("Connecting to MCP server at %s", SERVER_URL)
    try:
        async with streamablehttp_client(SERVER_URL) as (read, write, get_session_id):
            async with ClientSession(read, write) as session:
                logger.info("Initializing session...")
                await session.initialize()
                logger.info("Session established (id=%s)", get_session_id())

                tools = await session.list_tools()
                tool_names = [tool.name for tool in tools.tools]
                logger.info("Available tools: %s", tool_names)

                logger.info("Calling greeting tool...")
                result = await session.call_tool("greeting", arguments={"name": "Codex"})
                text_response = " ".join(_extract_text_segments(result.content))
                if text_response:
                    logger.info("Tool response: %s", text_response)
                else:
                    logger.info("Raw tool result: %s", result)
    except Exception:
        logger.exception("Failed to communicate with MCP server")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(run_client())
