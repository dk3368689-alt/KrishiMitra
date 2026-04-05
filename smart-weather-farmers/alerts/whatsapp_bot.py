from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
from backend.weather_api import get_weather_forecast
from ml_models.rainfall_predictor import predict_rainfall
from config import LAT, LON

app = Flask(__name__)

@app.route("/whatsapp", methods=['POST'])
def whatsapp_reply():
    incoming_msg = request.values.get('Body', '').lower()
    resp = MessagingResponse()
    msg = resp.message()
    
    if 'weather' in incoming_msg or 'mausam' in incoming_msg:
        forecast = get_weather_forecast(LAT, LON)
        rain = predict_rainfall()
        reply = f"Weather: {forecast}\\nRain prob: {rain}%"
    else:
        reply = "Send 'weather' or 'mausam' for update."
    
    msg.body(reply)
    return str(resp)

if __name__ == "__main__":
    app.run(debug=True, port=5000)

