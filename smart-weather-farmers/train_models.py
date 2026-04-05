from ml_models.rainfall_predictor import RainfallPredictor
from ml_models.irrigation_scheduler import calculate_irrigation_needs  # For demo
from ml_models.risk_detector import RiskDetector
print("Training all models...")

predictor = RainfallPredictor()
predictor.train('data/sample_weather_data.csv')

detector = RiskDetector()  # Self-trains
print("All models trained! Ready for predictions.")

# Demo irrigation model
forecast = {"2024-10-01": {"avg_temp": 30, "avg_humidity": 60, "total_rain": 2}}
print("Irrigation demo:", calculate_irrigation_needs(forecast))

