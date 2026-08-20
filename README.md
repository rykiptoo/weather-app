# Weather App

A clean, beginner-friendly weather application built with **Python** and **Streamlit**. Get real-time current weather and 7-day forecasts for any city in the world — powered by the free [Open-Meteo API](https://open-meteo.com/) with no API key required.

## Features

- **City Search** — Search any city worldwide by name
- **Current Weather** — Temperature, feels-like temperature, humidity, wind speed, and weather condition
- **7-Day Forecast** — Daily maximum and minimum temperatures with weather descriptions
- **Error Handling** — Friendly messages for invalid cities, network errors, and API issues
- **Responsive Design** — Clean interface that works on desktop and mobile browsers
- **Caching** — Smart caching reduces API calls while keeping data fresh

## Technologies Used

| Technology | Purpose |
|---|---|
| [Python](https://www.python.org/) | Core programming language |
| [Streamlit](https://streamlit.io/) | Web application framework |
| [Requests](https://docs.python-requests.org/) | HTTP client for API calls |
| [Open-Meteo API](https://open-meteo.com/) | Free weather and geocoding data |
| [Pytest](https://docs.pytest.org/) | Automated testing framework |
| [Git](https://git-scm.com/) | Version control |

## Project Structure

```
weather-app/
├── app.py                          # Main Streamlit application
├── weather_service.py              # API communication layer
├── requirements.txt                # Python dependencies
├── .gitignore                      # Git ignore rules
├── .streamlit/
│   └── config.toml                 # Streamlit theme and server config
├── README.md                       # Project documentation
├── TESTING.md                      # Manual testing checklist
└── tests/
    ├── __init__.py
    └── test_weather_service.py     # Automated unit tests
```

## Getting Started

### Prerequisites

- Python 3.10 or higher
- pip

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/yourusername/weather-app.git
cd weather-app
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

**3. Activate the virtual environment**

Windows (PowerShell):

```bash
.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
source .venv/bin/activate
```

> You should see `(.venv)` at the beginning of your terminal prompt when the virtual environment is active.

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
streamlit run app.py
```

The app will open automatically in your browser at `http://localhost:8501`.

### Run Tests

```bash
python -m pytest tests/ -v
```

All tests are mocked — no internet connection required.

## API Reference

This app uses two endpoints from the [Open-Meteo API](https://open-meteo.com/), both free and requiring no API key.

| Endpoint | Purpose | Documentation |
|---|---|---|
| Geocoding API | Converts city names to latitude/longitude coordinates | [Docs](https://open-meteo.com/en/docs/geocoding-api) |
| Weather Forecast API | Returns current conditions and daily forecasts | [Docs](https://open-meteo.com/en/docs) |

## Screenshots

<!-- Add screenshots of the app here -->

```
Screenshots coming soon.
```

## Deployment

### Streamlit Community Cloud

1. Push your repository to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Click **New app** and connect your GitHub repository
4. Set the main file path to `app.py`
5. Click **Deploy**

Your app will be live at `https://yourusername-weather-app-app-xxxxx.streamlit.app/`.

## Future Improvements

- [ ] Add hourly forecast view
- [ ] Add weather map visualization
- [ ] Add unit toggle (Celsius / Fahrenheit)
- [ ] Add search by current location (geolocation)
- [ ] Add favorite cities with local storage
- [ ] Add weather alerts and notifications
- [ ] Add dark mode toggle

## License

This project is open source.
