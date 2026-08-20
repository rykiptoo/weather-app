import streamlit as st

from weather_service import (
    WeatherServiceError,
    get_coordinates as _get_coordinates,
    get_current_weather as _get_current_weather,
    get_forecast as _get_forecast,
    get_weather_description,
)

st.set_page_config(page_title="Weather App", page_icon="🌤️", layout="centered")


@st.cache_data(ttl=24 * 60 * 60)
def get_coordinates(city: str) -> dict:
    return _get_coordinates(city)


@st.cache_data(ttl=10 * 60)
def get_current_weather(latitude: float, longitude: float) -> dict:
    return _get_current_weather(latitude, longitude)


@st.cache_data(ttl=30 * 60)
def get_forecast(latitude: float, longitude: float) -> list[dict]:
    return _get_forecast(latitude, longitude)


st.title("🌤️ Weather App")
st.markdown("Enter a city name to get the current weather and a 7-day forecast.")

city = st.text_input("City name", placeholder="e.g. Nairobi, London, Tokyo...")

if st.button("Search Weather", type="primary"):
    if not city.strip():
        st.warning("Please enter a city name before searching.")
    else:
        try:
            with st.spinner("Looking up city..."):
                location = get_coordinates(city)

            with st.spinner("Fetching weather data..."):
                current = get_current_weather(
                    location["latitude"], location["longitude"]
                )
                forecast = get_forecast(
                    location["latitude"], location["longitude"]
                )

            st.success(f"Found: **{location['name']}, {location['country']}**")

            condition = get_weather_description(current["weather_code"])

            st.subheader("Current Weather")

            st.markdown(
                f"**{location['name']}**, {location['country']}"
            )

            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Temperature", f"{current['temperature']}°C")
            with col2:
                st.metric("Feels Like", f"{current['apparent_temperature']}°C")
            with col3:
                st.metric("Condition", condition)

            col4, col5 = st.columns(2)
            with col4:
                st.metric("Humidity", f"{current['humidity']}%")
            with col5:
                st.metric("Wind Speed", f"{current['wind_speed']} km/h")

            if current.get("time"):
                st.caption(f"Observation time: {current['time']}")

            if forecast:
                st.divider()
                st.subheader("7-Day Forecast")

                header = st.columns([2, 3, 1, 1])
                header[0].markdown("**Date**")
                header[1].markdown("**Condition**")
                header[2].markdown("**Max**")
                header[3].markdown("**Min**")

                for day in forecast:
                    row = st.columns([2, 3, 1, 1])
                    row[0].markdown(day["date"])
                    row[1].markdown(day["description"])
                    row[2].markdown(f"{day['max_temperature']}°C")
                    row[3].markdown(f"{day['min_temperature']}°C")
            else:
                st.warning("Forecast data is currently unavailable.")

        except WeatherServiceError as exc:
            st.error(str(exc))
        except Exception:
            st.error("An unexpected error occurred. Please try again.")
