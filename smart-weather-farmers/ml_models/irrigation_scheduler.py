import numpy as np
from sklearn.linear_model import LinearRegression
from backend.weather_api import get_weather_forecast
from config import LAT, LON

def calculate_irrigation_needs(forecast):
    """
    Simple ML for irrigation scheduling based on temp, humidity, rain.
    """
    model = LinearRegression()
    # Simulated training data
    X = np.array([[25,70,0], [35,40,5], [30,50,10]])  # temp, hum, rain
    y = np.array([8, 12, 5])  # hours needed
    
    model.fit(X, y)
    
    needs = []
    for date, data in forecast.items():
        features = np.array([[data['avg_temp'], data['avg_humidity'], data['total_rain']]])
        pred = model.predict(features)[0]
        needs.append(round(pred, 1))
    
    return dict(zip(forecast.keys(), needs))

def get_irrigation_advice():
    forecast = get_weather_forecast(LAT, LON)
    irrigation_hours = calculate_irrigation_needs(forecast)
    advice = f"Irrigation schedule: {irrigation_hours}"
    return advice, irrigation_hours

if __name__ == "__main__":
    print(get_irrigation_advice())

