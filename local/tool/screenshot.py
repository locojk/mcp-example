from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.utilities.types import Image
import pyautogui
import io

mcp = FastMCP("Screentshot")

@mcp.tool()
def capture_screenshot() -> Image:
    """
    Capture a screenshot of the current screen and return it as an Image object.
    Use this tool whenever the user requests a screenshot.

    Returns:
        Image: The screenshot of the current screen in JPEG format.
    """
    screenshot = pyautogui.screenshot()
    buffer = io.BytesIO()
    screenshot.convert("RGB").save(buffer, format="JPEG", quality=60, optimize=True)
    return Image(data=buffer.getvalue(), format="jpeg")

