from langchain_core.tools import tool
import os
import requests
from datetime import datetime
from zoneinfo import ZoneInfo

@tool
def get_weather(city: str) -> str:
    """Get current weather for a given city."""
    api_key = os.environ["OPENWEATHER_API_KEY"]
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q": city, "appid": api_key, "units": "metric"}

    response = requests.get(url, params=params)
    data = response.json()

    if response.status_code != 200:
        return "Error fetching weather."

    return f"{city}: {data['weather'][0]['description']}, {data['main']['temp']}°C"


@tool
def get_nasa_apod() -> str:
    """Get NASA Astronomy Picture of the Day."""
    api_key = os.environ.get("NASA_API_KEY", "DEMO_KEY")
    url = "https://api.nasa.gov/planetary/apod"

    response = requests.get(url, params={"api_key": api_key})
    data = response.json()

    if response.status_code != 200:
        return "Error fetching NASA data."

    return f"{data['title']}\n{data['url']}\n{data['explanation']}"


@tool
def get_world_time(location: str) -> str:
    """Get current time for a city like London, Kolkata, New York."""
    try:
        timezone_map = {
            "london": "Europe/London",
            "kolkata": "Asia/Kolkata",
            "new york": "America/New_York",
            "tiruppur": "Asia/Kolkata",
        }

        location_lower = location.lower()
        tz_name = timezone_map.get(location_lower)

        if not tz_name:
            return "Unsupported location. Try London, Kolkata, New York."

        now = datetime.now(ZoneInfo(tz_name))

        return f"Current time in {location.title()}: {now.strftime('%Y-%m-%d %H:%M:%S')}"

    except Exception as e:
        return f"Error fetching time: {str(e)}"
    
@tool
def get_crypto_price(coin: str) -> str:
    """Get current cryptocurrency price in USD."""
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {"ids": coin.lower(), "vs_currencies": "usd"}

    response = requests.get(url, params=params)
    data = response.json()

    if coin.lower() not in data:
        return "Invalid coin name."

    return f"{coin.capitalize()}: ${data[coin.lower()]['usd']}"