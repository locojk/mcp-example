from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Resources")

# This is a resource, just a resource
@mcp.resource("inventory://overview")
def get_inventory_overview() -> str:
    """
    Returns overview of inventory
    """

    # Sample inventory overview
    overview = """
    Inventory Overview:
    - Coffee
    - Tea
    - Cookies
    """

    return overview.strip()


inventory_id_to_price = {
    "123": "6.99",
    "456": "17.99",
    "789": "84.99"
}

inventory_name_to_id = {
    "Coffee": "123",
    "Tea": "456",
    "Cookies": "789"
}

# This is a resource template with a input variable {item_id}
@mcp.resource("inventory://{item_id}/price")
def get_inventory_price_from_id(item_id: str) -> str:
    """
    Returns the price of the item from the inventory
    """
    return inventory_id_to_price[item_id]

# This is a resource template with a input variable {item_name}
@mcp.resource("inventory://{item_name}/id")
def get_inventory_id_from_name(item_name: str) -> str:
    """
    Returns the id of the item from the inventory
    """
    return inventory_name_to_id[item_name]


if __name__ == "__main__":
    mcp.run()