"""
Level 2 - Task 3: API Integration — Weather Checker
------------------------------------------------------
Fetches current weather data for any city using the
Open-Meteo API (free, no API key required) together with
the Nominatim geocoding API to convert a city name to
latitude/longitude coordinates.

Install dependencies:
    pip install requests
"""

import requests

# ── API endpoints ────────────────────────────────────────────────────────────

# Nominatim (OpenStreetMap) — converts a city name to (lat, lon)
GEOCODING_URL = "https://nominatim.openstreetmap.org/search"

# Open-Meteo — returns current weather for given coordinates (no key needed)
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

# WMO weather interpretation codes → human-readable descriptions
# https://open-meteo.com/en/docs#weathervariables
WMO_CODES = {
    0: "Clear sky",
    1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
    45: "Fog", 48: "Icy fog",
    51: "Light drizzle", 53: "Moderate drizzle", 55: "Dense drizzle",
    61: "Slight rain", 63: "Moderate rain", 65: "Heavy rain",
    71: "Slight snow", 73: "Moderate snow", 75: "Heavy snow",
    80: "Slight showers", 81: "Moderate showers", 82: "Violent showers",
    95: "Thunderstorm",
}


def geocode_city(city_name):
    """
    Use Nominatim to look up (latitude, longitude, display_name) for a city.
    Returns a tuple (lat: float, lon: float, display_name: str).
    Raises ValueError if the city is not found.
    """
    params = {
        "q": city_name,
        "format": "json",
        "limit": 1,  # We only need the top result
    }
    headers = {
        # Nominatim requires a descriptive User-Agent per its usage policy
        "User-Agent": "WeatherApp/1.0 (educational-project)"
    }

    response = requests.get(GEOCODING_URL, params=params, headers=headers, timeout=10)
    response.raise_for_status()
    results = response.json()

    if not results:
        raise ValueError(f"City '{city_name}' not found. Try a different spelling.")

    best = results[0]
    return float(best["lat"]), float(best["lon"]), best["display_name"]


def fetch_weather(lat, lon):
    """
    Call Open-Meteo for current weather at (lat, lon).
    Returns a dict with temperature, wind speed, and weather code.
    """
    params = {
        "latitude": lat,
        "longitude": lon,
        # Request current weather variables
        "current": [
            "temperature_2m",        # Air temperature at 2 m in °C
            "apparent_temperature",  # Feels-like temperature in °C
            "relative_humidity_2m",  # Relative humidity in %
            "wind_speed_10m",        # Wind speed at 10 m in km/h
            "weather_code",          # WMO weather interpretation code
        ],
        "wind_speed_unit": "kmh",
        "timezone": "auto",          # Infer timezone from coordinates
    }

    response = requests.get(WEATHER_URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()

    # The "current" key holds the values we requested
    current = data["current"]
    return {
        "temperature":    current["temperature_2m"],
        "feels_like":     current["apparent_temperature"],
        "humidity":       current["relative_humidity_2m"],
        "wind_speed":     current["wind_speed_10m"],
        "weather_code":   current["weather_code"],
        "time":           current["time"],
    }


def display_weather(city_display, weather):
    """Print a nicely formatted weather report to the console."""
    condition = WMO_CODES.get(weather["weather_code"], "Unknown")

    print("\n" + "=" * 45)
    print(f"  📍 {city_display}")
    print(f"  🕐 {weather['time']}")
    print("=" * 45)
    print(f"  🌡️  Temperature : {weather['temperature']} °C")
    print(f"  🤔 Feels like  : {weather['feels_like']} °C")
    print(f"  💧 Humidity    : {weather['humidity']} %")
    print(f"  💨 Wind speed  : {weather['wind_speed']} km/h")
    print(f"  ☁️  Condition   : {condition}")
    print("=" * 45 + "\n")


def main():
    print("===== Weather Checker (Open-Meteo) =====\n")

    while True:
        city = input("Enter a city name (or 'quit' to exit): ").strip()

        if city.lower() in ("quit", "q", "exit"):
            print("Goodbye!")
            break

        if not city:
            print("Please enter a city name.")
            continue

        try:
            # Step 1: Convert city name → coordinates
            lat, lon, display_name = geocode_city(city)

            # Step 2: Fetch weather for those coordinates
            weather = fetch_weather(lat, lon)

            # Step 3: Display results
            display_weather(display_name, weather)

        except ValueError as e:
            # City not found
            print(f"⚠️  {e}")
        except requests.exceptions.ConnectionError:
            print("❌ Network error: Could not connect. Check your internet connection.")
        except requests.exceptions.HTTPError as e:
            print(f"❌ HTTP error: {e}")
        except Exception as e:
            print(f"❌ Unexpected error: {e}")


if __name__ == "__main__":
    main()
