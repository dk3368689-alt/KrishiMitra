from twilio.rest import Client
from gtts import gTTS
import pygame
import io
import os
from config import TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, FARMER_PHONE, TWILIO_WHATSAPP_NUMBER

client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)

def send_sms_alert(phone, message):
    """Send SMS alert via Twilio."""
    try:
        client.messages.create(
            body=message,
            from_='+15017122661',  # Twilio trial number (update)
            to=phone
        )
        print(f"SMS sent to {phone}")
    except Exception as e:
        print(f"SMS error: {e}")

def send_whatsapp_alert(phone, message):
    """Send WhatsApp alert via Twilio."""
    try:
        client.messages.create(
            body=message,
            from_=TWILIO_WHATSAPP_NUMBER,
            to=f"whatsapp:{phone}"
        )
        print(f"WhatsApp sent to {phone}")
    except Exception as e:
        print(f"WhatsApp error: {e}")

def send_voice_alert(phone, message, lang='en'):
    """Send voice alert using gTTS (play locally or Twilio). Simulates edge device."""
    try:
        tts = gTTS(text=message, lang=lang, slow=False)
        tts.save("alert.mp3")
        
        # Play locally (for demo)
        pygame.mixer.init()
        pygame.mixer.music.load("alert.mp3")
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            pygame.time.wait(100)
        
        os.remove("alert.mp3")
        print(f"Voice alert played ({lang})")
        
        # TODO: Integrate Twilio Voice Call for real
    except Exception as e:
        print(f"Voice error: {e}")

if __name__ == "__main__":
    send_sms_alert(FARMER_PHONE, "Test SMS")
    send_whatsapp_alert(FARMER_PHONE, "Test WhatsApp")
    send_voice_alert(FARMER_PHONE, "Test voice alert. High rain expected!", 'hi')

