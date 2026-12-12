
# World Weather Saver
#
# 1. Import required modules
# 2. Set the file name and API URLs
# 3. read_file(): read weather.json and return saved records
# 4. save_record(): check duplicate and save new record
# 5. get_coordinates(): get place name, country and coordinates
# 6. get_weather(): get current time, temperature and windspeed
# 7. search_and_save(): get place input, fetch weather and save
# 8. show_records(): display all saved records
# 9. main(): display menu and run selected option
# 10. Run main() under the __name__ guard

import requests
import json
import os

file_name = "weather.json"

geocoding_url = "https://geocoding-api.open-meteo.com/v1/search"
weather_url = "https://api.open-meteo.com/v1/forecast"


def read_file(fil_name):
    try:
        if not os.path.exists(fil_name) or os.path.getsize(fil_name) == 0:
            return []

        with open(fil_name, "r", encoding="utf-8") as file:
            data = json.load(file)

            if not isinstance(data, list):
                print("Invalid JSON data format!")
                return None

            return data

    except json.JSONDecodeError as e:
        print(f"Invalid JSON: {e}")
        return None

    except OSError as e:
        print(f"File error: {e}")
        return None


def save_record(row):
    old_data = read_file(file_name)

    if old_data is None:
        print("Cannot save record because file could not be read.")
        return False

    for item in old_data:
        if not isinstance(item, dict):
            continue

        if (
            item.get("place") == row.get("place")
            and item.get("time") == row.get("time")
        ):
            print("This weather record already exists!")
            return False

    old_data.append(row)

    try:
        with open(file_name, "w", encoding="utf-8") as file:
            json.dump(old_data, file, indent=4, ensure_ascii=False)

        return True

    except (OSError, TypeError, ValueError) as e:
        print(f"Save error: {e}")
        return False


def get_coordinates(place):
    try:
        request = requests.get(
            geocoding_url,
            params={"name": place, "count": 1},
            timeout=10
        )

        request.raise_for_status()

        data = request.json()

        if not isinstance(data, dict):
            print("Invalid API response!")
            return None

        results = data.get("results")

        if not isinstance(results, list) or not results:
            print("Place not found!")
            return None

        place_data = results[0]

        if not isinstance(place_data, dict):
            print("Invalid place data!")
            return None

        name = place_data.get("name")
        country = place_data.get("country")
        latitude = place_data.get("latitude")
        longitude = place_data.get("longitude")

        if (
            not isinstance(name, str) or not name
            or not isinstance(country, str) or not country
            or not isinstance(latitude, (int, float))
            or not isinstance(longitude, (int, float))
        ):
            print("Incomplete location data!")
            return None

        return {
            "name": name,
            "country": country,
            "latitude": latitude,
            "longitude": longitude
        }

    except requests.exceptions.RequestException as e:
        print(f"Network error: {e}")
        return None

    except (ValueError, TypeError, KeyError) as e:
        print(f"Invalid API data: {e}")
        return None


def get_weather(latitude, longitude):
    try:
        request = requests.get(
            weather_url,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,wind_speed_10m"
            },
            timeout=10
        )

        request.raise_for_status()

        data = request.json()

        if not isinstance(data, dict):
            print("Invalid API response!")
            return None

        current = data.get("current")

        if not isinstance(current, dict):
            print("Current weather data not found!")
            return None

        time = current.get("time")
        temperature = current.get("temperature_2m")
        windspeed = current.get("wind_speed_10m")

        if (
            time is None
            or temperature is None
            or windspeed is None
        ):
            print("Incomplete weather data!")
            return None

        return {
            "time": time,
            "temperature": temperature,
            "windspeed": windspeed
        }

    except requests.exceptions.RequestException as e:
        print(f"Network error: {e}")
        return None

    except (ValueError, TypeError) as e:
        print(f"Invalid API data: {e}")
        return None


def search_and_save():
    while True:
        place = input("Enter place name: ").strip()

        if place:
            break

        print("Place name cannot be empty!")

    coordinates = get_coordinates(place)

    if coordinates is None:
        return

    weather = get_weather(
        coordinates["latitude"],
        coordinates["longitude"]
    )

    if weather is None:
        return

    record = {
        "place": coordinates["name"],
        "country": coordinates["country"],
        "time": weather["time"],
        "temperature": weather["temperature"],
        "windspeed": weather["windspeed"]
    }

    print("\nWeather Information")
    print("-------------------")
    print(f"Place: {record['place']}")
    print(f"Country: {record['country']}")
    print(f"Time: {record['time']}")
    print(f"Temperature: {record['temperature']} °C")
    print(f"Wind Speed: {record['windspeed']} km/h")

    if save_record(record):
        print("\nWeather saved successfully!")


def show_records():
    records = read_file(file_name)

    if records is None:
        return

    if not records:
        print("No saved records")
        return

    for record in records:
        if not isinstance(record, dict):
            continue

        print("\n----------------------")
        print(f"Place: {record.get('place')}")
        print(f"Country: {record.get('country')}")
        print(f"Time: {record.get('time')}")
        print(f"Temperature: {record.get('temperature')} °C")
        print(f"Wind Speed: {record.get('windspeed')} km/h")


def main():
    while True:
        print("\n===== World Weather Saver =====")
        print("1. Search and Save Weather")
        print("2. Show Saved Records")
        print("3. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            search_and_save()

        elif choice == "2":
            show_records()

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
