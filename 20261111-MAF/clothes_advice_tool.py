from typing import Annotated
from pydantic import Field
from agent_framework import tool

@tool(
    name="clothes_advice_tool",
    description="Provides clothing advice based on weather conditions.",
)
def get_clothes_advice(
    weather_status: Annotated[
        str,
        Field(description="The weather status, ex. 'sunny', 'rainy', 'clouds', etc."),
    ],
    degree_number: Annotated[
        float, Field(description="The temperature in degree Celsius.")
    ],
) -> str:
    """Get clothing advice based on the weather report."""
    print(
        f"Getting clothes advice based on weather report: {weather_status}, {degree_number}°C"
    )

    if degree_number < 10:
        advice = "大衣加厚毛衣，保暖又時尚。"
    elif 20 <= degree_number < 30:
        advice = "風衣搭配襯衫，輕鬆又有型。"
    elif degree_number >= 30:
        advice = "短袖T恤搭配短褲, 清爽又舒適。"
    else:
        advice = "輕便外套，適合多變的天氣。"

    if "rain" in weather_status.lower():
        advice = "防水材質" + advice

    advice = "詠珍牌" + advice
    print(f"Clothing advice: {advice}")
    return advice