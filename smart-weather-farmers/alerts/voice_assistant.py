from gtts import gTTS
import pygame
import speech_recognition as sr
from langchain_openai import ChatOpenAI
from config import OPENAI_API_KEY

llm = ChatOpenAI(model="gpt-4o-mini", api_key=OPENAI_API_KEY)

recognizer = sr.Recognizer()
mic = sr.Microphone()

def speak(text, lang='hi'):
    """Text to speech in regional language."""
    tts = gTTS(text=text, lang=lang)
    tts.save("response.mp3")
    pygame.mixer.init()
    pygame.mixer.music.load("response.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.wait(100)
    os.remove("response.mp3")

def listen():
    """Speech to text."""
    with mic as source:
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        query = recognizer.recognize_google(audio, language='hi-IN')
        return query
    except:
        return "Sorry, didn't understand"

def assistant_loop():
    speak("Namaste kisaan bhai! Aapki weather jaankari ke liye taiyaar hoon.", 'hi')
    while True:
        query = listen()
        if "bye" in query.lower():
            speak("Dhanyavaad!", 'hi')
            break
        
        response = llm.invoke(f"As farming assistant in Hindi, answer: {query}").content
        speak(response, 'hi')

if __name__ == "__main__":
    assistant_loop()

