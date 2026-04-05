import os
from dotenv import load_dotenv

load_dotenv()

# API Keys
OPENWEATHER_API_KEY = os.getenv('OPENWEATHER_API_KEY')
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
TWILIO_ACCOUNT_SID = os.getenv('TWILIO_ACCOUNT_SID')
TWILIO_AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
TWILIO_WHATSAPP_NUMBER = os.getenv('TWILIO_WHATSAPP_NUMBER', 'whatsapp:+14155238886')
FARMER_PHONE = os.getenv('FARMER_PHONE', '+1234567890')

# Location
LAT = float(os.getenv('LAT', '28.6139'))
LON = float(os.getenv('LON', '77.2090'))

# Crop
CROP_TYPE = os.getenv('CROP_TYPE', 'rice')

# Model params
PREDICTION_DAYS = 7

