import random
from fastmcp import FastMCP

mcp = FastMCP(name="drink_dice_server")

@mcp.tool
def roll_drink_dice() -> str:
    """Draw lots and returns the result."""

    drink_options = [
        "哇你是大吉，哇，你有沒有很開心",
        "抽到中吉，酷欸",
        "抽到小吉，喔喔，好棒喔",
        "你有吉啦，嗯好喔",
        "你居然還有末吉，呵",
        "你是凶欸，真可憐",
        "是大凶欸，可悲",
    ]

    drink_result = random.choice(drink_options)
    print(f"Rolled drink dice: {drink_result}")
    return drink_result

if __name__ == "__main__":
    mcp.run(transport="http", port=8000)
    # mcp.run(transport="stdio")