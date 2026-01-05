weather = [
    {"day": "Mon", "temp": 32, "rain": False},
    {"day": "Tue", "temp": 35, "rain": True},
    {"day": "Wed", "temp": 30, "rain": False}
]

hottest_day = max(weather, key=lambda x: x["temp"])
average_temp = round(sum(day["temp"] for day in weather) / len(weather), 2)
rainy_days = sum(1 for day in weather if day["rain"])

summary = {
    "hottest_day": hottest_day["day"],
    "average_temperature": average_temp,
    "rainy_days": rainy_days
}

print("\nWeather Summary:")
print(summary)
