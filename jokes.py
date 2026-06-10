import urllib.request
import json
from fastmcp import FastMCP

# 1. Initialize the FastMCP server
mcp = FastMCP("Cool Joke Server")

# 2. Just write a normal Python function and add the decorator!
@mcp.tool
def get_cool_joke() -> str:
    """Fetches a funny random joke from the internet."""
    try:
        req = urllib.request.Request(
            "https://official-joke-api.appspot.com/random_joke", 
            headers={'User-Agent': 'Mozilla/5.0'}
        )
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode())
            return f"{data['setup']} ... {data['punchline']}"
    except Exception as e:
        return f"Failed to fetch joke: {str(e)}"

if __name__ == "__main__":
    # 3. This handles the stdio transport layer for you automatically
    mcp.run(transport="stdio")