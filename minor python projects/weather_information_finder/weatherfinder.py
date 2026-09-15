import requests
import json
import os


# ----------------------------------------------------------
# SETTINGS
# ----------------------------------------------------------

geocoding_url = "https://geocoding-api.open-meteo.com/v1/search"
weather_url = "https://api.open-meteo.com/v1/forecast"

history_file = "weather_history.json"


# ----------------------------------------------------------
# WEATHER CODE CONVERTER
# ----------------------------------------------------------

def get_weather_description(code):

    weather_codes = {
        0: "Clear Sky",
        1: "Mainly Clear",
        2: "Partly Cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing Rime Fog",
        51: "Light Drizzle",
        53: "Moderate Drizzle",
        55: "Dense Drizzle",
        56: "Light Freezing Drizzle",
        57: "Dense Freezing Drizzle",
        61: "Slight Rain",
        63: "Moderate Rain",
        65: "Heavy Rain",
        66: "Light Freezing Rain",
        67: "Heavy Freezing Rain",
        71: "Slight Snow",
        73: "Moderate Snow",
        75: "Heavy Snow",
        77: "Snow Grains",
        80: "Slight Rain Showers",
        81: "Moderate Rain Showers",
        82: "Violent Rain Showers",
        85: "Slight Snow Showers",
        86: "Heavy Snow Showers",
        95: "Thunderstorm",
        96: "Thunderstorm with Slight Hail",
        99: "Thunderstorm with Heavy Hail"
    }

    return weather_codes.get(
        code,
        "Unknown Weather Condition"
    )


# ----------------------------------------------------------
# LOAD SEARCH HISTORY
# ----------------------------------------------------------

def load_history():

    if not os.path.exists(history_file):
        return []

    try:

        with open(
            history_file,
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)

        if isinstance(data, list):
            return data

        return []

    except:

        return []


# ----------------------------------------------------------
# SAVE SEARCH HISTORY
# ----------------------------------------------------------

def save_history(history):

    with open(
        history_file,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            history,
            file,
            indent=4
        )


# ----------------------------------------------------------
# FIND CITY COORDINATES
# ----------------------------------------------------------

def find_city(city):

    parameters = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    try:

        response = requests.get(
            geocoding_url,
            params=parameters,
            timeout=10
        )

    except requests.exceptions.Timeout:

        print("\nRequest timed out.")
        print("Please check your internet connection.")

        return None

    except requests.exceptions.ConnectionError:

        print("\nUnable to connect to the weather API.")
        print("Please check your internet connection.")

        return None

    except requests.exceptions.RequestException:

        print("\nSomething went wrong with the API request.")

        return None

    if response.status_code != 200:

        print("\nGeocoding API error.")
        print("Status Code:", response.status_code)

        return None

    try:

        data = response.json()

    except:

        print("\nUnable to read API response.")

        return None

    results = data.get(
        "results",
        []
    )

    if len(results) == 0:

        return None

    return results[0]


# ----------------------------------------------------------
# GET WEATHER DATA
# ----------------------------------------------------------

def get_weather(latitude, longitude):

    parameters = {

        "latitude": latitude,

        "longitude": longitude,

        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "apparent_temperature,"
            "precipitation,"
            "weather_code,"
            "wind_speed_10m,"
            "wind_direction_10m"
        ),

        # 5-DAY FORECAST
        "daily": (
            "temperature_2m_max,"
            "temperature_2m_min,"
            "weather_code,"
            "precipitation_probability_max"
        ),

        "forecast_days": 5,

        "temperature_unit": "celsius",

        "wind_speed_unit": "kmh",

        "timezone": "auto"
    }

    try:

        response = requests.get(
            weather_url,
            params=parameters,
            timeout=10
        )

    except requests.exceptions.Timeout:

        print("\nWeather request timed out.")

        return None

    except requests.exceptions.ConnectionError:

        print("\nUnable to connect to weather server.")

        return None

    except requests.exceptions.RequestException:

        print("\nSomething went wrong with weather API.")

        return None

    if response.status_code != 200:

        print("\nWeather API error.")
        print("Status Code:", response.status_code)

        return None

    try:

        return response.json()

    except:

        print("\nUnable to read weather data.")

        return None


# ----------------------------------------------------------
# SEARCH WEATHER
# ----------------------------------------------------------

def search_weather():

    city = input(
        "\nEnter city name: "
    ).strip()

    if city == "":

        print("\nCity name cannot be empty.")

        input("\nPress ENTER to continue...")

        return

    print("\nSearching for", city, "...")

    location = find_city(city)

    if location is None:

        print(
            "\nCity not found."
        )

        print(
            "Try entering a correct city name."
        )

        input("\nPress ENTER to continue...")

        return

    latitude = location.get(
        "latitude"
    )

    longitude = location.get(
        "longitude"
    )

    weather_data = get_weather(
        latitude,
        longitude
    )

    if weather_data is None:

        input("\nPress ENTER to continue...")

        return

    current = weather_data.get(
        "current",
        {}
    )

    # ------------------------------------------------------
    # LOCATION INFORMATION
    # ------------------------------------------------------

    city_name = location.get(
        "name",
        city
    )

    country = location.get(
        "country",
        "Unknown"
    )

    timezone = weather_data.get(
        "timezone",
        "Unknown"
    )

    # ------------------------------------------------------
    # CURRENT WEATHER INFORMATION
    # ------------------------------------------------------

    temperature = current.get(
        "temperature_2m",
        "N/A"
    )

    feels_like = current.get(
        "apparent_temperature",
        "N/A"
    )

    humidity = current.get(
        "relative_humidity_2m",
        "N/A"
    )

    precipitation = current.get(
        "precipitation",
        "N/A"
    )

    wind_speed = current.get(
        "wind_speed_10m",
        "N/A"
    )

    wind_direction = current.get(
        "wind_direction_10m",
        "N/A"
    )

    weather_code = current.get(
        "weather_code"
    )

    weather_description = get_weather_description(
        weather_code
    )

    # ------------------------------------------------------
    # DISPLAY RESULTS
    # ------------------------------------------------------

    print("\n")
    print("=" * 60)
    print("                 WEATHER INFORMATION")
    print("=" * 60)

    print("\nLocation")
    print("-" * 60)

    print(
        "City             :",
        city_name
    )

    print(
        "Country          :",
        country
    )

    print(
        "Latitude         :",
        latitude
    )

    print(
        "Longitude        :",
        longitude
    )

    print(
        "Timezone         :",
        timezone
    )

    # ------------------------------------------------------
    # CURRENT WEATHER
    # ------------------------------------------------------

    print("\nCurrent Weather")
    print("-" * 60)

    print(
        "Temperature      :",
        temperature,
        "°C"
    )

    print(
        "Feels Like       :",
        feels_like,
        "°C"
    )

    print(
        "Humidity         :",
        humidity,
        "%"
    )

    print(
        "Wind Speed       :",
        wind_speed,
        "km/h"
    )

    print(
        "Wind Direction   :",
        wind_direction,
        "°"
    )

    print(
        "Precipitation    :",
        precipitation,
        "mm"
    )

    print(
        "Weather          :",
        weather_description
    )

    # ------------------------------------------------------
    # 5-DAY FORECAST
    # ------------------------------------------------------

    daily = weather_data.get(
        "daily",
        {}
    )

    dates = daily.get(
        "time",
        []
    )

    max_temperatures = daily.get(
        "temperature_2m_max",
        []
    )

    min_temperatures = daily.get(
        "temperature_2m_min",
        []
    )

    forecast_codes = daily.get(
        "weather_code",
        []
    )

    rain_probability = daily.get(
        "precipitation_probability_max",
        []
    )

    print("\n5-Day Forecast")
    print("-" * 60)

    for i in range(len(dates)):

        print(
            "\nDate             :",
            dates[i]
        )

        print(
            "Temperature      :",
            min_temperatures[i],
            "°C -",
            max_temperatures[i],
            "°C"
        )

        print(
            "Weather          :",
            get_weather_description(
                forecast_codes[i]
            )
        )

        print(
            "Rain Probability :",
            rain_probability[i],
            "%"
        )

    print("=" * 60)

    # ------------------------------------------------------
    # SAVE HISTORY
    # ------------------------------------------------------

    history = load_history()

    history_entry = {

        "city": city_name,

        "country": country,

        "temperature": temperature,

        "feels_like": feels_like,

        "humidity": humidity,

        "wind_speed": wind_speed,

        "weather": weather_description
    }

    history.append(
        history_entry
    )

    save_history(history)

    print(
        "\nWeather search saved to weather_history.json."
    )

    input(
        "\nPress ENTER to continue..."
    )


# ----------------------------------------------------------
# VIEW SEARCH HISTORY
# ----------------------------------------------------------

def view_history():

    history = load_history()

    print("\n")
    print("=" * 60)
    print("                  WEATHER HISTORY")
    print("=" * 60)

    if len(history) == 0:

        print("\nNo weather searches found.")

        input(
            "\nPress ENTER to continue..."
        )

        return

    for number, item in enumerate(
        history,
        start=1
    ):

        print(
            "\nSearch",
            number
        )

        print("-" * 60)

        print(
            "City:",
            item.get(
                "city",
                "Unknown"
            )
        )

        print(
            "Country:",
            item.get(
                "country",
                "Unknown"
            )
        )

        print(
            "Temperature:",
            item.get(
                "temperature",
                "N/A"
            ),
            "°C"
        )

        print(
            "Feels Like:",
            item.get(
                "feels_like",
                "N/A"
            ),
            "°C"
        )

        print(
            "Humidity:",
            item.get(
                "humidity",
                "N/A"
            ),
            "%"
        )

        print(
            "Wind Speed:",
            item.get(
                "wind_speed",
                "N/A"
            ),
            "km/h"
        )

        print(
            "Weather:",
            item.get(
                "weather",
                "Unknown"
            )
        )

    print("=" * 60)

    input(
        "\nPress ENTER to continue..."
    )


# ----------------------------------------------------------
# CLEAR HISTORY
# ----------------------------------------------------------

def clear_history():

    history = load_history()

    if len(history) == 0:

        print(
            "\nWeather history is already empty."
        )

        input(
            "\nPress ENTER to continue..."
        )

        return

    confirm = input(
        "\nAre you sure you want to clear history? (yes/no): "
    ).strip().lower()

    if confirm == "yes":

        save_history([])

        print(
            "\nWeather history cleared successfully."
        )

    else:

        print(
            "\nOperation cancelled."
        )

    input(
        "\nPress ENTER to continue..."
    )


# ----------------------------------------------------------
# MAIN MENU
# ----------------------------------------------------------

def main():

    while True:

        print("\n\n")

        print("=" * 60)
        print("             WEATHER INFORMATION FINDER")
        print("=" * 60)

        print("1. Search Weather")
        print("2. View Search History")
        print("3. Clear Search History")
        print("4. Exit")

        print("=" * 60)

        choice = input(
            "Enter your choice: "
        ).strip()

        if choice == "1":

            search_weather()

        elif choice == "2":

            view_history()

        elif choice == "3":

            clear_history()

        elif choice == "4":

            print(
                "\nThank you for using"
            )

            print(
                "Weather Information Finder!"
            )

            print(
                "\nProgram closed successfully."
            )

            break

        else:

            print(
                "\nInvalid choice."
            )

            print(
                "Please enter a number from 1 to 4."
            )

            input(
                "\nPress ENTER to continue..."
            )


# ----------------------------------------------------------
# START PROGRAM
# ----------------------------------------------------------

main()