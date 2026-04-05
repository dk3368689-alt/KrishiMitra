import pandas as pd
import numpy as np
from prophet import Prophet
import warnings
warnings.filterwarnings('ignore')

from backend.weather_api import get_weather_forecast
from config import LAT, LON, PREDICTION_DAYS

class RainfallPredictor:
    def __init__(self):
        self.model = None
        # Load or train model
    
    def train(self, historical_data_path='data/historical_weather.csv'):
        # Simulate training with sample data
        dates = pd.date_range(start='2020-01-01', end='2024-01-01', freq='D')
        rain = np.random.poisson(5, len(dates)) + np.sin(np.arange(len(dates))/365*2*np.pi)*10
        df = pd.DataFrame({'ds': dates, 'y': rain})
        
        self.model = Prophet(daily_seasonality=True, yearly_seasonality=True)
        self.model.fit(df)
        print("Rainfall model trained!")
    
    def predict_rainfall(self, lat, lon, days=PREDICTION_DAYS):
        if self.model is None:
            self.train()
        
        future = self.model.make_future_dataframe(periods=days)
        forecast = self.model.predict(future)
        prob = forecast['yhat'][-days:].mean() / 20 * 100  # Normalize to prob %
        return round(min(max(prob, 0), 100), 2)

# Global instance
predictor = RainfallPredictor()

def predict_rainfall(lat=LAT, lon=LON):
    """Wrapper for easy use"""
    current_forecast = get_weather_forecast(lat, lon)
    if 'error' in current_forecast:
        return 50.0  # Default
    return predictor.predict_rainfall(lat, lon)

if __name__ == "__main__":
    print(predict_rainfall())

