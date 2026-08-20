import requests

GEOCODING_API = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_API = "https://api.open-meteo.com/v1/forecast"


class WeatherServiceError(Exception):
    """Base exception for weather service errors."""


class CityNotFoundError(WeatherServiceError):
    """Raised when the city cannot be found."""


class APIConnectionError(WeatherServiceError):
    """Raised when the API cannot be reached."""


class APITimeoutError(WeatherServiceError):
    """Raised when the API does not respond in time."""


class APIServiceError(WeatherServiceError):
    """Raised when the API returns an unexpected response."""


def get_coordinates(city: str) -> dict:
    """Get the coordinates and country for a given city name.

    Uses the Open-Meteo geocoding API to convert a city name into
    geographic coordinates and country information.

    Args:
        city: The name of the city to geocode. Must be a non-empty string.

    Returns:
        A dictionary with the following keys on success:
            - name (str): The official city name from the API.
            - country (str): The country the city is located in.
            - latitude (float): The city's latitude in decimal degrees.
            - longitude (float): The city's longitude in decimal degrees.

    Raises:
        CityNotFoundError: If the city cannot be found or input is empty.
        APIConnectionError: If the geocoding API cannot be reached.
        APITimeoutError: If the API does not respond in time.
        APIServiceError: If the API returns an unexpected or malformed response.
    """
    if not city or not city.strip():
        raise CityNotFoundError("Please enter a city name.")

    try:
        response = requests.get(
            GEOCODING_API,
            params={"name": city.strip(), "count": 1, "language": "en"},
            timeout=10,
        )
        response.raise_for_status()
    except requests.ConnectionError as exc:
        raise APIConnectionError(
            "Could not connect to the geocoding service. "
            "Please check your internet connection."
        ) from exc
    except requests.Timeout as exc:
        raise APITimeoutError(
            "The geocoding service took too long to respond. "
            "Please try again."
        ) from exc
    except requests.HTTPError as exc:
        raise APIServiceError(
            "The geocoding service returned an error. "
            "Please try again later."
        ) from exc

    try:
        data = response.json()
        results = data.get("results")

        if not results or not isinstance(results, list) or len(results) == 0:
            raise CityNotFoundError(
                f"City \"{city.strip()}\" not found. "
                "Please check the spelling and try again."
            )

        first = results[0]

        return {
            "name": first["name"],
            "country": first.get("country", "Unknown"),
            "latitude": float(first["latitude"]),
            "longitude": float(first["longitude"]),
        }
    except (KeyError, TypeError, ValueError, IndexError) as exc:
        raise APIServiceError(
            "Received an unexpected response from the geocoding service."
        ) from exc


def get_current_weather(latitude: float, longitude: float) -> dict:
    """Get current weather conditions for a given location.

    Args:
        latitude: Latitude in decimal degrees (range: -90 to 90).
        longitude: Longitude in decimal degrees (range: -180 to 180).

    Returns:
        A dictionary with the following keys on success:
            - temperature (float): Current temperature in Celsius.
            - apparent_temperature (float): Feels-like temperature in Celsius.
            - humidity (int): Relative humidity as a percentage.
            - wind_speed (float): Wind speed in km/h.
            - weather_code (int): WMO weather interpretation code.
            - time (str): ISO 8601 observation time.

    Raises:
        APIServiceError: If latitude/longitude are invalid.
        APIConnectionError: If the weather API cannot be reached.
        APITimeoutError: If the API does not respond in time.
        APIServiceError: If the API returns an unexpected or malformed response.
    """
    if not (-90 <= latitude <= 90) or not (-180 <= longitude <= 180):
        raise APIServiceError("Invalid coordinates provided.")

    try:
        response = requests.get(
            WEATHER_API,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": ",".join([
                    "temperature_2m",
                    "apparent_temperature",
                    "relative_humidity_2m",
                    "wind_speed_10m",
                    "weather_code",
                ]),
            },
            timeout=10,
        )
        response.raise_for_status()
    except requests.ConnectionError as exc:
        raise APIConnectionError(
            "Could not connect to the weather service. "
            "Please check your internet connection."
        ) from exc
    except requests.Timeout as exc:
        raise APITimeoutError(
            "The weather service took too long to respond. "
            "Please try again."
        ) from exc
    except requests.HTTPError as exc:
        raise APIServiceError(
            "The weather service returned an error. "
            "Please try again later."
        ) from exc

    try:
        data = response.json()
        current = data.get("current")

        if not current or not isinstance(current, dict):
            raise APIServiceError(
                "Received an unexpected response from the weather service."
            )

        return {
            "temperature": float(current["temperature_2m"]),
            "apparent_temperature": float(current["apparent_temperature"]),
            "humidity": int(current["relative_humidity_2m"]),
            "wind_speed": float(current["wind_speed_10m"]),
            "weather_code": int(current["weather_code"]),
            "time": str(current.get("time", "")),
        }
    except (KeyError, TypeError, ValueError) as exc:
        raise APIServiceError(
            "Received an unexpected response from the weather service."
        ) from exc


def get_forecast(latitude: float, longitude: float) -> list[dict]:
    """Get a 7-day weather forecast for a given location.

    Args:
        latitude: Latitude in decimal degrees (range: -90 to 90).
        longitude: Longitude in decimal degrees (range: -180 to 180).

    Returns:
        A list of 7 dictionaries, one per day, each containing:
            - date (str): The forecast date in YYYY-MM-DD format.
            - max_temperature (float): Daily maximum temperature in Celsius.
            - min_temperature (float): Daily minimum temperature in Celsius.
            - weather_code (int): WMO weather interpretation code.
            - description (str): Human-readable weather description.

    Raises:
        APIServiceError: If latitude/longitude are invalid.
        APIConnectionError: If the weather API cannot be reached.
        APITimeoutError: If the API does not respond in time.
        APIServiceError: If the API returns an unexpected or malformed response.
    """
    if not (-90 <= latitude <= 90) or not (-180 <= longitude <= 180):
        raise APIServiceError("Invalid coordinates provided.")

    try:
        response = requests.get(
            WEATHER_API,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "daily": "weather_code,temperature_2m_max,temperature_2m_min",
                "timezone": "auto",
                "forecast_days": 7,
            },
            timeout=10,
        )
        response.raise_for_status()
    except requests.ConnectionError as exc:
        raise APIConnectionError(
            "Could not connect to the weather service. "
            "Please check your internet connection."
        ) from exc
    except requests.Timeout as exc:
        raise APITimeoutError(
            "The weather service took too long to respond. "
            "Please try again."
        ) from exc
    except requests.HTTPError as exc:
        raise APIServiceError(
            "The weather service returned an error. "
            "Please try again later."
        ) from exc

    try:
        data = response.json()
        daily = data.get("daily")

        if not daily or not isinstance(daily, dict):
            raise APIServiceError(
                "Received an unexpected response from the weather service."
            )

        dates = daily["time"]
        max_temps = daily["temperature_2m_max"]
        min_temps = daily["temperature_2m_min"]
        codes = daily["weather_code"]

        if not all([dates, max_temps, min_temps, codes]):
            raise APIServiceError(
                "Received an unexpected response from the weather service."
            )

        forecast = []
        for i in range(len(dates)):
            forecast.append({
                "date": str(dates[i]),
                "max_temperature": float(max_temps[i]),
                "min_temperature": float(min_temps[i]),
                "weather_code": int(codes[i]),
                "description": get_weather_description(int(codes[i])),
            })

        return forecast
    except (KeyError, TypeError, ValueError, IndexError) as exc:
        raise APIServiceError(
            "Received an unexpected response from the weather service."
        ) from exc


WMO_CODES: dict[int, str] = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Foggy",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    56: "Light freezing drizzle",
    57: "Dense freezing drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    66: "Light freezing rain",
    67: "Heavy freezing rain",
    71: "Slight snow fall",
    73: "Moderate snow fall",
    75: "Heavy snow fall",
    77: "Snow grains",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    85: "Slight snow showers",
    86: "Heavy snow showers",
    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    99: "Thunderstorm with heavy hail",
}


def get_weather_description(code: int) -> str:
    """Convert a WMO weather code to a human-readable description.

    Uses the World Meteorological Organization weather interpretation
    codes returned by the Open-Meteo API.

    Args:
        code: WMO weather interpretation code (integer).

    Returns:
        A human-readable weather description string.
        Returns "Unknown weather condition" for unsupported codes.
    """
    return WMO_CODES.get(code, "Unknown weather condition")
