import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from backend.weather_api import get_weather_forecast
from backend.langchain_agent import generate_advisory
from ml_models.rainfall_predictor import predict_rainfall
from alerts.alert_system import send_sms_alert, send_whatsapp_alert, send_voice_alert
from config import LAT, LON, FARMER_PHONE, CROP_TYPE

def main():
    print("Smart Weather Intelligence for Farmers")
    
    # Get current forecast
    forecast = get_weather_forecast(LAT, LON)
    print("Current Forecast:", forecast)
    
    # Predict rainfall
    rain_prob = predict_rainfall(LAT, LON)
    print(f"Rainfall Probability (7 days): {rain_prob}%")
    
    # Generate advisory
    advisory = generate_advisory(forecast, rain_prob, CROP_TYPE)
    print("Farming Advisory:", advisory)
    
    # Check risks and alert if high
    if rain_prob > 70:
        alert_msg = f"High rain risk ({rain_prob}%)! {advisory}"
        send_sms_alert(FARMER_PHONE, alert_msg)
        send_whatsapp_alert(FARMER_PHONE, alert_msg)
        send_voice_alert(FARMER_PHONE, alert_msg, lang='hi')  # Hindi
        print("Alerts sent!")

if __name__ == "__main__":
    main()

