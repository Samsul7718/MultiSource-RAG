import requests

# Open-Meteo API endpoints
GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
OPEN_METEO_URL = "https://api.open-meteo.com/v1/forecast"


def get_city_coordinates(city: str) -> dict:
    """Find a city's coordinates anywhere in the world."""

    params = {
        "name": city,
        "count": 10,
        "language": "en",
        "format": "json",
    }

    response = requests.get(
        GEOCODING_URL,
        params=params,
        timeout=15,
    )
    response.raise_for_status()

    data = response.json()

    if not data.get("results"):
        raise ValueError(f"City not found: {city}")

    # Return the first matching location
    return data["results"][0]


def fetch_current_weather(
    latitude: float,
    longitude: float,
    timezone: str,
) -> dict:
    """Fetch current weather using geographic coordinates."""

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "apparent_temperature,"
            "precipitation,"
            "weather_code,"
            "wind_speed_10m"
        ),
        "timezone": timezone,
    }

    response = requests.get(
        OPEN_METEO_URL,
        params=params,
        timeout=15,
    )
    response.raise_for_status()

    return response.json()