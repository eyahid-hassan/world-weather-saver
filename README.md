# World Weather Saver

A command-line Python program that finds the current weather for any city or place in the world and saves it to a JSON file.

This is a learning project, built with AI assistance, to practice working with two APIs, JSON files, and error handling in Python.

## Features

- Search any place by name (for example: Dhaka, Tokyo, Paris)
- Look up the place's coordinates, then get its current temperature and wind speed
- Save each result to `weather.json`
- Show all saved records
- Handle empty input, unknown places, network problems, and bad API responses without crashing

## How to run

1. Install Python 3.
2. Install the required library:
   ```
   pip install requests
   ```
3. Run the program:
   ```
   python world_weather_saver.py
   ```

## Menu

```
1. Search and Save Weather
2. Show Saved Records
3. Exit
```

## APIs used

No API key is needed for either of them.

- [Open-Meteo Geocoding API](https://open-meteo.com/en/docs/geocoding-api): turns a place name into latitude and longitude
- [Open-Meteo Forecast API](https://open-meteo.com/en/docs): returns the current weather for those coordinates

## What I practiced

- Using the output of one API as the input of another
- `requests` (`params`, `timeout`, `raise_for_status()`)
- Reading nested JSON safely with `.get()`
- Reading and writing JSON files without losing old data
- `try/except` and input validation
- Splitting code into small functions
