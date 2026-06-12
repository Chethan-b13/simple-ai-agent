from langchain_core.tools import tool


@tool
def calculator(expression: str):
    """Calculate a mathematical expression."""

    return str(eval(expression))


@tool
def get_weather(city: str):
    """
    returns the current weather of a city
    """

    fake_weather_data = {
        "bangalore": "24°C, Cloudy",
        "mysore": "26°C, Sunny",
        "delhi": "35°C, Hot"
    }

    return fake_weather_data.get(
        city.lower(),
        "Weather data not found"
    )


tools = [
    calculator,
    get_weather
]