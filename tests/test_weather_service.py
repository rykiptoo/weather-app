from unittest.mock import patch, MagicMock

import pytest

from weather_service import (
    APIConnectionError,
    APIServiceError,
    APITimeoutError,
    CityNotFoundError,
    get_coordinates,
    get_current_weather,
    get_forecast,
    get_weather_description,
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _make_mock_response(json_data, status_code=200):
    mock = MagicMock()
    mock.json.return_value = json_data
    mock.status_code = status_code
    mock.raise_for_status.return_value = None
    return mock


# ---------------------------------------------------------------------------
# get_coordinates
# ---------------------------------------------------------------------------

class TestGetCoordinates:

    @patch("weather_service.requests.get")
    def test_valid_city_returns_coordinates(self, mock_get):
        mock_get.return_value = _make_mock_response({
            "results": [
                {
                    "name": "Nairobi",
                    "country": "Kenya",
                    "latitude": -1.29207,
                    "longitude": 36.82195,
                }
            ]
        })

        result = get_coordinates("Nairobi")

        assert result["name"] == "Nairobi"
        assert result["country"] == "Kenya"
        assert result["latitude"] == -1.29207
        assert result["longitude"] == 36.82195

    @patch("weather_service.requests.get")
    def test_valid_city_calls_correct_url(self, mock_get):
        mock_get.return_value = _make_mock_response({
            "results": [
                {
                    "name": "Tokyo",
                    "country": "Japan",
                    "latitude": 35.6895,
                    "longitude": 139.69171,
                }
            ]
        })

        get_coordinates("Tokyo")

        mock_get.assert_called_once()
        args, kwargs = mock_get.call_args
        assert "geocoding-api.open-meteo.com" in args[0]
        assert kwargs["params"]["name"] == "Tokyo"

    @patch("weather_service.requests.get")
    def test_invalid_city_raises_not_found(self, mock_get):
        mock_get.return_value = _make_mock_response({"results": []})

        with pytest.raises(CityNotFoundError):
            get_coordinates("Xyzzyplugh")

    def test_empty_input_raises_not_found(self):
        with pytest.raises(CityNotFoundError):
            get_coordinates("")

    def test_whitespace_input_raises_not_found(self):
        with pytest.raises(CityNotFoundError):
            get_coordinates("   ")

    def test_none_input_raises_not_found(self):
        with pytest.raises(CityNotFoundError):
            get_coordinates(None)

    @patch("weather_service.requests.get")
    def test_connection_error_raises_connection_error(self, mock_get):
        import requests as req

        mock_get.side_effect = req.ConnectionError

        with pytest.raises(APIConnectionError):
            get_coordinates("London")

    @patch("weather_service.requests.get")
    def test_timeout_error_raises_timeout_error(self, mock_get):
        import requests as req

        mock_get.side_effect = req.Timeout

        with pytest.raises(APITimeoutError):
            get_coordinates("London")

    @patch("weather_service.requests.get")
    def test_http_error_raises_service_error(self, mock_get):
        import requests as req

        mock_response = MagicMock()
        mock_response.raise_for_status.side_effect = req.HTTPError(
            "500 Server Error"
        )
        mock_get.return_value = mock_response

        with pytest.raises(APIServiceError):
            get_coordinates("London")

    @patch("weather_service.requests.get")
    def test_malformed_response_raises_service_error(self, mock_get):
        mock_get.return_value = _make_mock_response({
            "results": [{"latitude": "not_a_number"}]
        })

        with pytest.raises(APIServiceError):
            get_coordinates("London")

    @patch("weather_service.requests.get")
    def test_missing_results_key_raises_not_found(self, mock_get):
        mock_get.return_value = _make_mock_response({"unexpected": "data"})

        with pytest.raises(CityNotFoundError):
            get_coordinates("London")


# ---------------------------------------------------------------------------
# get_current_weather
# ---------------------------------------------------------------------------

class TestGetCurrentWeather:

    @patch("weather_service.requests.get")
    def test_valid_coordinates_return_weather(self, mock_get):
        mock_get.return_value = _make_mock_response({
            "current": {
                "time": "2026-08-21T12:00",
                "temperature_2m": 22.5,
                "apparent_temperature": 21.0,
                "relative_humidity_2m": 65,
                "wind_speed_10m": 12.3,
                "weather_code": 2,
            }
        })

        result = get_current_weather(-1.29207, 36.82195)

        assert result["temperature"] == 22.5
        assert result["apparent_temperature"] == 21.0
        assert result["humidity"] == 65
        assert result["wind_speed"] == 12.3
        assert result["weather_code"] == 2
        assert result["time"] == "2026-08-21T12:00"

    @patch("weather_service.requests.get")
    def test_valid_coordinates_call_correct_url(self, mock_get):
        mock_get.return_value = _make_mock_response({
            "current": {
                "time": "2026-08-21T12:00",
                "temperature_2m": 20.0,
                "apparent_temperature": 19.0,
                "relative_humidity_2m": 50,
                "wind_speed_10m": 5.0,
                "weather_code": 0,
            }
        })

        get_current_weather(51.5, -0.12)

        args, kwargs = mock_get.call_args
        assert "api.open-meteo.com" in args[0]
        assert kwargs["params"]["latitude"] == 51.5
        assert kwargs["params"]["longitude"] == -0.12

    def test_invalid_latitude_raises_service_error(self):
        with pytest.raises(APIServiceError):
            get_current_weather(999, 0)

    def test_invalid_longitude_raises_service_error(self):
        with pytest.raises(APIServiceError):
            get_current_weather(0, 999)

    def test_invalid_negative_latitude_raises_service_error(self):
        with pytest.raises(APIServiceError):
            get_current_weather(-91, 0)

    @patch("weather_service.requests.get")
    def test_connection_error_raises_connection_error(self, mock_get):
        import requests as req

        mock_get.side_effect = req.ConnectionError

        with pytest.raises(APIConnectionError):
            get_current_weather(51.5, -0.12)

    @patch("weather_service.requests.get")
    def test_timeout_error_raises_timeout_error(self, mock_get):
        import requests as req

        mock_get.side_effect = req.Timeout

        with pytest.raises(APITimeoutError):
            get_current_weather(51.5, -0.12)

    @patch("weather_service.requests.get")
    def test_http_error_raises_service_error(self, mock_get):
        import requests as req

        mock_response = MagicMock()
        mock_response.raise_for_status.side_effect = req.HTTPError("500")
        mock_get.return_value = mock_response

        with pytest.raises(APIServiceError):
            get_current_weather(51.5, -0.12)

    @patch("weather_service.requests.get")
    def test_missing_current_key_raises_service_error(self, mock_get):
        mock_get.return_value = _make_mock_response({"current": None})

        with pytest.raises(APIServiceError):
            get_current_weather(51.5, -0.12)

    @patch("weather_service.requests.get")
    def test_malformed_current_data_raises_service_error(self, mock_get):
        mock_get.return_value = _make_mock_response({
            "current": {"temperature_2m": "not_a_number"}
        })

        with pytest.raises(APIServiceError):
            get_current_weather(51.5, -0.12)

    @patch("weather_service.requests.get")
    def test_missing_weather_code_key_raises_service_error(self, mock_get):
        mock_get.return_value = _make_mock_response({
            "current": {
                "time": "2026-08-21T12:00",
                "temperature_2m": 20.0,
                "apparent_temperature": 19.0,
                "relative_humidity_2m": 50,
                "wind_speed_10m": 5.0,
            }
        })

        with pytest.raises(APIServiceError):
            get_current_weather(51.5, -0.12)


# ---------------------------------------------------------------------------
# get_forecast
# ---------------------------------------------------------------------------

class TestGetForecast:

    @patch("weather_service.requests.get")
    def test_valid_coordinates_return_forecast(self, mock_get):
        mock_get.return_value = _make_mock_response({
            "daily": {
                "time": ["2026-08-21", "2026-08-22"],
                "temperature_2m_max": [25.0, 27.0],
                "temperature_2m_min": [15.0, 16.0],
                "weather_code": [0, 63],
            }
        })

        result = get_forecast(-1.29207, 36.82195)

        assert len(result) == 2
        assert result[0]["date"] == "2026-08-21"
        assert result[0]["max_temperature"] == 25.0
        assert result[0]["min_temperature"] == 15.0
        assert result[0]["weather_code"] == 0
        assert result[0]["description"] == "Clear sky"
        assert result[1]["description"] == "Moderate rain"

    @patch("weather_service.requests.get")
    def test_forecast_returns_seven_days(self, mock_get):
        days = [f"2026-08-{21 + i}" for i in range(7)]
        mock_get.return_value = _make_mock_response({
            "daily": {
                "time": days,
                "temperature_2m_max": [25.0] * 7,
                "temperature_2m_min": [15.0] * 7,
                "weather_code": [0] * 7,
            }
        })

        result = get_forecast(-1.29207, 36.82195)

        assert len(result) == 7

    @patch("weather_service.requests.get")
    def test_forecast_calls_correct_url(self, mock_get):
        mock_get.return_value = _make_mock_response({
            "daily": {
                "time": ["2026-08-21"],
                "temperature_2m_max": [25.0],
                "temperature_2m_min": [15.0],
                "weather_code": [0],
            }
        })

        get_forecast(51.5, -0.12)

        args, kwargs = mock_get.call_args
        assert "api.open-meteo.com" in args[0]
        assert kwargs["params"]["latitude"] == 51.5
        assert kwargs["params"]["forecast_days"] == 7

    def test_invalid_latitude_raises_service_error(self):
        with pytest.raises(APIServiceError):
            get_forecast(999, 0)

    def test_invalid_longitude_raises_service_error(self):
        with pytest.raises(APIServiceError):
            get_forecast(0, 999)

    @patch("weather_service.requests.get")
    def test_connection_error_raises_connection_error(self, mock_get):
        import requests as req

        mock_get.side_effect = req.ConnectionError

        with pytest.raises(APIConnectionError):
            get_forecast(51.5, -0.12)

    @patch("weather_service.requests.get")
    def test_timeout_error_raises_timeout_error(self, mock_get):
        import requests as req

        mock_get.side_effect = req.Timeout

        with pytest.raises(APITimeoutError):
            get_forecast(51.5, -0.12)

    @patch("weather_service.requests.get")
    def test_http_error_raises_service_error(self, mock_get):
        import requests as req

        mock_response = MagicMock()
        mock_response.raise_for_status.side_effect = req.HTTPError("500")
        mock_get.return_value = mock_response

        with pytest.raises(APIServiceError):
            get_forecast(51.5, -0.12)

    @patch("weather_service.requests.get")
    def test_missing_daily_key_raises_service_error(self, mock_get):
        mock_get.return_value = _make_mock_response({"daily": None})

        with pytest.raises(APIServiceError):
            get_forecast(51.5, -0.12)

    @patch("weather_service.requests.get")
    def test_malformed_daily_data_raises_service_error(self, mock_get):
        mock_get.return_value = _make_mock_response({
            "daily": {"time": ["2026-08-21"], "temperature_2m_max": "bad"}
        })

        with pytest.raises(APIServiceError):
            get_forecast(51.5, -0.12)

    @patch("weather_service.requests.get")
    def test_empty_forecast_lists_raises_service_error(self, mock_get):
        mock_get.return_value = _make_mock_response({
            "daily": {
                "time": [],
                "temperature_2m_max": [],
                "temperature_2m_min": [],
                "weather_code": [],
            }
        })

        with pytest.raises(APIServiceError):
            get_forecast(51.5, -0.12)


# ---------------------------------------------------------------------------
# get_weather_description
# ---------------------------------------------------------------------------

class TestGetWeatherDescription:

    def test_clear_sky(self):
        assert get_weather_description(0) == "Clear sky"

    def test_partly_cloudy(self):
        assert get_weather_description(2) == "Partly cloudy"

    def test_rain(self):
        assert get_weather_description(63) == "Moderate rain"

    def test_snow(self):
        assert get_weather_description(75) == "Heavy snow fall"

    def test_thunderstorm(self):
        assert get_weather_description(95) == "Thunderstorm"

    def test_fog(self):
        assert get_weather_description(45) == "Foggy"

    def test_drizzle(self):
        assert get_weather_description(51) == "Light drizzle"

    def test_freezing_rain(self):
        assert get_weather_description(66) == "Light freezing rain"

    def test_unknown_code_returns_fallback(self):
        assert get_weather_description(999) == "Unknown weather condition"

    def test_negative_code_returns_fallback(self):
        assert get_weather_description(-1) == "Unknown weather condition"
