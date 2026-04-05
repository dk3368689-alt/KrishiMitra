import numpy as np
from sklearn.ensemble import RandomForestClassifier
from backend.weather_api import get_weather_forecast
from ml_models.rainfall_predictor import predict_rainfall
from config import LAT, LON

class RiskDetector:
    def __init__(self):
        self.model = RandomForestClassifier(n_estimators=100)
        # Train on simulated data
        X = np.array([[35,20,80,90], [40,10,95,50], [28,80,20,30]])  # temp, wind, hum, rain_prob
        y = np.array([1,1,0])  # 1=high risk
        self.model.fit(X, y)
    
    def detect_risks(self, forecast, rain_prob):
        risks = []
        for date, data in forecast.items():
            features = np.array([[data['avg_temp'], 10, data['avg_humidity'], rain_prob]])  # Assume wind=10
            risk_prob = self.model.predict_proba(features)[0][1] * 100
            if risk_prob > 70:
                risks.append(f"{date}: Extreme weather risk {risk_prob:.1f}%")
        return risks

detector = RiskDetector()

def get_risk_alerts():
    forecast = get_weather_forecast(LAT, LON)
    rain_prob = predict_rainfall()
    risks = detector.detect_risks(forecast, rain_prob)
    return risks if risks else ["No extreme risks detected."]

if __name__ == "__main__":
    print(get_risk_alerts())

