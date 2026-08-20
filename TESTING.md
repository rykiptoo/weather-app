# Weather App — Manual Testing Checklist

## How to Use

1. Run the app: `streamlit run app.py`
2. Complete each test in order
3. Mark Pass or Fail in the Result column
4. Add notes in the Notes column if needed

---

## 1. Application Startup

| Test ID | Scenario | Steps | Expected Result | Result |
|---------|----------|-------|-----------------|--------|
| TC-01 | App loads without errors | Open `http://localhost:8501` in browser | App loads, title "Weather App" visible, text input and Search button displayed | Pass / Fail |
| TC-02 | Page icon displays | Check browser tab | Weather icon visible in browser tab | Pass / Fail |
| TC-03 | Description text visible | Read below title | "Enter a city name to get the current weather and a 7-day forecast." displayed | Pass / Fail |
| TC-04 | Input placeholder visible | Click into text input field | Placeholder "e.g. Nairobi, London, Tokyo..." visible | Pass / Fail |

---

## 2. Valid City Search

| Test ID | Scenario | Steps | Expected Result | Result |
|---------|----------|-------|-----------------|--------|
| TC-05 | Search London | Type "London" → click Search Weather | "Found: London, United Kingdom" success message, current weather displayed with temperature, feels like, humidity, wind, condition | Pass / Fail |
| TC-06 | Search with lowercase | Type "london" → click Search Weather | Same result as TC-05 (API is case-insensitive) | Pass / Fail |
| TC-07 | Search with extra spaces | Type "  London  " → click Search Weather | Trailing/leading spaces trimmed, results shown correctly | Pass / Fail |
| TC-08 | Current weather section | After successful search | Temperature, Feels Like, Condition, Humidity, Wind Speed all displayed with metric components | Pass / Fail |
| TC-09 | Observation time displayed | After successful search | Observation time shown as caption below weather metrics | Pass / Fail |
| TC-10 | Loading spinner visible | Click Search Weather and observe | Spinner "Looking up city..." visible briefly, then "Fetching weather data..." | Pass / Fail |

---

## 3. International Cities

| Test ID | Scenario | Steps | Expected Result | Result |
|---------|----------|-------|-----------------|--------|
| TC-11 | Tokyo, Japan | Type "Tokyo" → Search | Found: Tokyo, Japan — temperature and forecast displayed | Pass / Fail |
| TC-12 | New York, USA | Type "New York" → Search | Found: New York, United States — temperature and forecast displayed | Pass / Fail |
| TC-13 | Paris, France | Type "Paris" → Search | Found: Paris, France — temperature and forecast displayed | Pass / Fail |
| TC-14 | Sydney, Australia | Type "Sydney" → Search | Found: Sydney, Australia — temperature and forecast displayed | Pass / Fail |
| TC-15 | São Paulo, Brazil | Type "Sao Paulo" → Search | Found: São Paulo, Brazil — accented characters display correctly | Pass / Fail |
| TC-16 | Dubai, UAE | Type "Dubai" → Search | Found: Dubai, United Arab Emirates — temperature and forecast displayed | Pass / Fail |
| TC-17 | Mumbai, India | Type "Mumbai" → Search | Found: Mumbai, India — temperature and forecast displayed | Pass / Fail |

---

## 4. Kenyan Cities

| Test ID | Scenario | Steps | Expected Result | Result |
|---------|----------|-------|-----------------|--------|
| TC-18 | Nairobi | Type "Nairobi" → Search | Found: Nairobi, Kenya — current weather and 7-day forecast displayed | Pass / Fail |
| TC-19 | Mombasa | Type "Mombasa" → Search | Found: Mombasa, Kenya — temperature and forecast displayed | Pass / Fail |
| TC-20 | Kisumu | Type "Kisumu" → Search | Found: Kisumu, Kenya — temperature and forecast displayed | Pass / Fail |
| TC-21 | Nakuru | Type "Nakuru" → Search | Found: Nakuru, Kenya — temperature and forecast displayed | Pass / Fail |
| TC-22 | Eldoret | Type "Eldoret" → Search | Found: Eldoret, Kenya — temperature and forecast displayed | Pass / Fail |

---

## 5. Invalid City

| Test ID | Scenario | Steps | Expected Result | Result |
|---------|----------|-------|-----------------|--------|
| TC-23 | Completely made-up name | Type "Xyzzyplugh" → Search | Error: "City not found. Please check the spelling and try again." | Pass / Fail |
| TC-24 | Random characters | Type "asdfghjkl" → Search | Error message displayed, no crash | Pass / Fail |
| TC-25 | Numbers only | Type "12345" → Search | Error message displayed, no crash | Pass / Fail |
| TC-26 | Partial city name | Type "Lon" → Search | Either results for "Lon" or error message — no crash | Pass / Fail |
| TC-27 | Special characters | Type "!@#$%" → Search | Error message displayed, no crash | Pass / Fail |

---

## 6. Empty Input

| Test ID | Scenario | Steps | Expected Result | Result |
|---------|----------|-------|-----------------|--------|
| TC-28 | Empty search | Leave input blank → click Search | Warning: "Please enter a city name before searching." | Pass / Fail |
| TC-29 | Spaces only | Type "     " → click Search | Warning message displayed (same as TC-28) | Pass / Fail |
| TC-30 | Clear input after typing | Type "London" → clear field → Search | Warning message displayed | Pass / Fail |

---

## 7. Network Conditions

| Test ID | Scenario | Steps | Expected Result | Result |
|---------|----------|-------|-----------------|--------|
| TC-31 | Slow network | Throttle network in browser DevTools (Slow 3G) → search "London" | Spinner visible during loading, results appear after delay, no timeout error under normal conditions | Pass / Fail |
| TC-32 | Network disconnection | Disconnect from internet → click Search | Error: "Could not connect to the geocoding service..." message displayed | Pass / Fail |
| TC-33 | Reconnect after error | Reconnect internet → search again | App recovers, results displayed normally | Pass / Fail |

---

## 8. API Unavailable Scenario

| Test ID | Scenario | Steps | Expected Result | Result |
|---------|----------|-------|-----------------|--------|
| TC-34 | API temporarily down | If possible, block `api.open-meteo.com` in hosts file or firewall → search | Graceful error message displayed, no Python traceback visible | Pass / Fail |
| TC-35 | No traceback visible | Trigger any error (TC-23, TC-32, TC-34) | User sees friendly error message only, no raw Python stack trace | Pass / Fail |

---

## 9. Forecast Display

| Test ID | Scenario | Steps | Expected Result | Result |
|---------|----------|-------|-----------------|--------|
| TC-36 | 7-day forecast visible | Search any valid city → scroll down | "7-Day Forecast" section with header row (Date, Condition, Max, Min) | Pass / Fail |
| TC-37 | Forecast has 7 rows | Count forecast rows | Exactly 7 rows displayed, one per day | Pass / Fail |
| TC-38 | Forecast dates correct | Check dates | Dates are sequential starting from today | Pass / Fail |
| TC-39 | Forecast temperatures | Check Max and Min columns | Max temperature higher than Min for each day | Pass / Fail |
| TC-40 | Forecast conditions | Check Condition column | Human-readable descriptions (e.g. "Clear sky", "Moderate rain") not raw codes | Pass / Fail |
| TC-41 | Divider between sections | Check layout | Horizontal divider visible between Current Weather and 7-Day Forecast | Pass / Fail |

---

## 10. Mobile Browser Testing

| Test ID | Scenario | Steps | Expected Result | Result |
|---------|----------|-------|-----------------|--------|
| TC-42 | Open on mobile browser | Open `http://<your-ip>:8501` on phone | App loads, layout adjusts to mobile width | Pass / Fail |
| TC-43 | Search on mobile | Type city name and search on touch screen | Keyboard appears, input works, results display correctly | Pass / Fail |
| TC-44 | Scroll forecast on mobile | Swipe through forecast section | All 7 days visible and readable on small screen | Pass / Fail |
| TC-45 | Metric cards on mobile | Check current weather layout | Metric cards stack or resize appropriately, no horizontal overflow | Pass / Fail |

---

## 11. Screen Sizes

| Test ID | Scenario | Steps | Expected Result | Result |
|---------|----------|-------|-----------------|--------|
| TC-46 | Wide desktop (1920px) | Resize browser to 1920px wide | Layout centered, columns well-spaced | Pass / Fail |
| TC-47 | Standard desktop (1280px) | Resize browser to 1280px wide | All elements visible, no overflow | Pass / Fail |
| TC-48 | Narrow desktop (768px) | Resize browser to 768px wide | Columns stack, text readable | Pass / Fail |
| TC-49 | Tablet (768px portrait) | Resize to 768px × 1024px | App usable, forecast readable | Pass / Fail |

---

## 12. Application Restart

| Test ID | Scenario | Steps | Expected Result | Result |
|---------|----------|-------|-----------------|--------|
| TC-50 | Refresh page | Search a city → press F5 (refresh) | App reloads cleanly to initial state, no errors | Pass / Fail |
| TC-51 | Restart Streamlit server | Stop and rerun `streamlit run app.py` | App starts fresh, all functionality works | Pass / Fail |
| TC-52 | Second search clears first | Search "London" → then search "Tokyo" | Results update to Tokyo, London results replaced | Pass / Fail |

---

## 13. Automated Test Execution

| Test ID | Scenario | Steps | Expected Result | Result |
|---------|----------|-------|-----------------|--------|
| TC-53 | Run all tests | Run `python -m pytest tests/ -v` | All tests pass, 0 failures | Pass / Fail |
| TC-54 | Test count check | Check output for "passed" count | 43 tests collected and passed | Pass / Fail |
| TC-55 | No internet required | Disconnect internet → run tests | All tests still pass (mocked HTTP) | Pass / Fail |

---

## Summary

| Category | Tests | Pass | Fail |
|----------|-------|------|------|
| Startup (TC-01 to TC-04) | 4 | | |
| Valid Search (TC-05 to TC-10) | 6 | | |
| International (TC-11 to TC-17) | 7 | | |
| Kenyan Cities (TC-18 to TC-22) | 5 | | |
| Invalid City (TC-23 to TC-27) | 5 | | |
| Empty Input (TC-28 to TC-30) | 3 | | |
| Network (TC-31 to TC-33) | 3 | | |
| API Errors (TC-34 to TC-35) | 2 | | |
| Forecast (TC-36 to TC-41) | 6 | | |
| Mobile (TC-42 to TC-45) | 4 | | |
| Screen Sizes (TC-46 to TC-49) | 4 | | |
| Restart (TC-50 to TC-52) | 3 | | |
| Automated Tests (TC-53 to TC-55) | 3 | | |
| **Total** | **55** | | |
