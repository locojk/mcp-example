import asyncio
import logging
from pathlib import Path

from mcp import ClientSession, StdioServerParameters, types
from mcp.client.stdio import stdio_client


server_params = StdioServerParameters(
    # for local development
    command = "uv",
    args = ["run", "tool/weather.py"],
    
    # for remote development, but run locally
    # command = "npx",
    # args = ["-y", "@openbnb/mcp-server-airbnb", "--ignore-robots-txt"],
)

logger = logging.getLogger(__name__)


async def run_client():
    try:
        logger.info("Starting stdio client...")
        async with stdio_client(server_params) as (read, write):
            logger.info("Client connected, creating session...")
            async with ClientSession(read, write) as session:
                logger.info("Initializing session...")
                await session.initialize()

                logger.info("Session initialized, listing tools...")
                tool = await session.list_tools()
                logger.info("Available tools: %s", tool)

                logger.info("Calling tool...")
                result = await session.call_tool("get_weather", arguments={"location": "Tokyo"})

                #    result = await session.call_tool("airbnb_search", arguments={"location": "Tokyo"})

                logger.info("Result: %s", result)

    except Exception:
        logger.exception("An error occurred while running the client")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(run_client())
