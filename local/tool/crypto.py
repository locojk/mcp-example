from mcp.server.fastmcp import FastMCP
import requests

mcp = FastMCP("Crypto")

@mcp.tool()
def get_cryptocurrency_price(crypto: str) -> str:
    """
    Gets the price of a cryptocurrency.

    Args:
        crypto: Symbol of the cryptocurrency (e.g., 'bitcoin', 'ethereum').

    Returns:
        str: The current USD price of the given cryptocurrency or an error message.
    """
    try:
        # Use CoinGecko API to fetch current price in USD
        url = "https://api.coingecko.com/api/v3/simple/price"
        params = {"ids": crypto.lower(), "vs_currencies": "usd"}
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        if crypto.lower() not in data:
            return f"Could not find price for {crypto}."
        price = data[crypto.lower()]["usd"]
        return f"The current price of {crypto} is ${price:.2f} USD."
    except requests.RequestException as exc:
        return f"Error fetching price for {crypto}: {exc}"
