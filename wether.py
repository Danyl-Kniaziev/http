import requests

latitude = input("Широта: ")
longitude = input("Довгота: ")

url = (
    "https://api.open-meteo.com/v1/forecast"
    f"?latitude={latitude}"
    f"&longitude={longitude}"
    "&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
)

response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    current = data["current"]

    print("\nПоточна погода:")
    print(f"Температура: {current['temperature_2m']} °C")
    print(f"Вологість: {current['relative_humidity_2m']} %")
    print(f"Вітер: {current['wind_speed_10m']} км/год")
else:
    print("Помилка отримання даних")