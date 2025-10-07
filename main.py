
import requests

def get_weather(latitude, longitude):
    base_url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current_weather": True,
        "hourly": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m",
        "daily": "weather_code,temperature_2m_max,temperature_2m_min,sunrise,sunset,precipitation_sum,wind_speed_10m_max",
        "timezone": "auto"
    }
    response = requests.get(base_url, params=params)
    response.raise_for_status()  # Raise an exception for HTTP errors
    return response.json()

def display_weather(weather_data):
    current = weather_data["current_weather"]
    hourly = weather_data["hourly"]
    daily = weather_data["daily"]
    timezone = weather_data["timezone"]

    print(f"Weather in {timezone}:")
    print(f"Current Temperature: {current["temperature"]} {weather_data["current_weather_units"]["temperature"]}")
    print(f"Wind Speed: {current["windspeed"]} {weather_data["current_weather_units"]["windspeed"]}")
    print(f"Weather Code: {current["weathercode"]}")

    print("\nHourly Forecast:")
    for i in range(5):
        print(f"  {hourly["time"][i].split("T")[1]}: {hourly["temperature_2m"][i]} {weather_data["hourly_units"]["temperature_2m"]}, Wind: {hourly["wind_speed_10m"][i]} {weather_data["hourly_units"]["wind_speed_10m"]}")

    print("\nDaily Forecast:")
    for i in range(3):
        print(f"  {daily["time"][i]}: Max Temp: {daily["temperature_2m_max"][i]} {weather_data["daily_units"]["temperature_2m_max"]}, Min Temp: {daily["temperature_2m_min"][i]} {weather_data["daily_units"]["temperature_2m_min"]}")

if __name__ == "__main__":
    # Example: London coordinates
    latitude = 51.5074
    longitude = 0.1278

    try:
        weather_data = get_weather(latitude, longitude)
        display_weather(weather_data)
    except requests.exceptions.RequestException as e:
        print(f"Error fetching weather data: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

