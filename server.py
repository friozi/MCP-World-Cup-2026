from mcp.server.fastmcp import FastMCP
from providers.worldcup import WorldCupProvider


mcp = FastMCP("World Cup MCP")

provider = WorldCupProvider()

@mcp.tool()
def get_today_matches():
    """
    Returns a list of matches scheduled for today in the World Cup 2026.
    """
    return provider.get_today_matches()

if __name__ == "__main__":
    mcp.run()