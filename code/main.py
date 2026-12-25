import os
import livekit
import groq
import speech_recognition as sr
import pyttsx3
from livekit import rtc

# LiveKit API Setup
LIVEKIT_HOST = "wss://chatbot-project-uf8m6m3f.livekit.cloud"
LIVEKIT_API_KEY = os.environ.get("LIVEKIT_API_KEY")
LIVEKIT_API_SECRET = os.environ.get("LIVEKIT_API_SECRET")

# OpenAI API Setup
groq_api_key = os.environ.get("GROQ_API_KEY")
if not all([LIVEKIT_API_KEY, LIVEKIT_API_SECRET, groq_api_key]):
    raise RuntimeError("Missing required environment variables: LIVEKIT_API_KEY, LIVEKIT_API_SECRET, GROQ_API_KEY (see .env.example).")
    
client = groq.Groq(api_key=groq_api_key)
# Speech Recognition
recognizer = sr.Recognizer()

# Text-to-Speech (TTS)
tts_engine = pyttsx3.init()

# LiveKit Room Connect

room = rtc.Room()
room.connect(LIVEKIT_HOST, LIVEKIT_API_KEY, LIVEKIT_API_SECRET)

def listen():
    with sr.Microphone() as source:
        print("🎤 Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print(f"🗣 You: {text}")
        return text
    except sr.UnknownValueError:
        print(" Could not understand audio")
        return None
    except sr.RequestError:
        print(" Speech Recognition Error")
        return None

def speak(text):
    tts_engine.say(text)
    tts_engine.runAndWait()

def chat_with_groq(prompt):
    """
    Sends user input to Groq API and returns the chatbot's response.
    """
    try:
        response = client.chat.completions.create(
            model="llama3-8b-8192",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
    except groq.BadRequestError as e:
        print(f" Error: {e}")
        return "I am currently facing an issue. Please try again later."

while True:
    user_input = listen()
    if user_input:
        response = chat_with_groq(user_input)
        print("🤖 Bot:", response)
        speak(response)
