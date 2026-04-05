import requests
from config import OPENWEATHER_API_KEY, LAT, LON, PREDICTION_DAYS

BASE_URL = "http://api.openweathermap.org/data/2.5/forecast"

def get_weather_forecast(lat, lon):
    """
    Fetch 5-day hyperlocal weather forecast from OpenWeatherMap.
    """
    params = {
        'lat': lat,
        'lon': lon,
        'appid': OPENWEATHER_API_KEY,
        'units': 'metric',
        'cnt': PREDICTION_DAYS * 8  # 3-hour intervals
    }
    
    try:
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        data = response.json()
        
        # Aggregate daily forecast
        daily = {}
        for item in data['list']:
            date = item['dt_txt'].split(' ')[0]
            if date not in daily:
                daily[date] = {'temp': [], 'rain': 0, 'humidity': []}
            daily[date]['temp'].append(item['main']['temp'])
            if 'rain' in item:
                daily[date]['rain'] += item['rain'].get('3h', 0)
            daily[date]['humidity'].append(item['main']['humidity'])
        
        forecast = {date: {
            'avg_temp': sum(temps)/len(temps),
            'total_rain': rain,
            'avg_humidity': sum(hums)/len(hums)
        } for date, vals in daily.items()}
        
        return forecast
        
    except Exception as e:
        print(f"Weather API error: {e}")
        return {"error": "API key or network issue"}

if __name__ == "__main__":
    print(get_weather_forecast(LAT, LON))

