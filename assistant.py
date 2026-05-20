import speech_recognition as sr
import pyttsx3
import webbrowser
from openai import OpenAI
from datetime import datetime

# OpenAI API Key
client = OpenAI(
    api_key="sk-...5GMA"
)

# Voice Engine
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 170)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You:", command)
        return command.lower()

    except:
        return ""

speak("Hello Shadan, I am your AI assistant")

while True:

    command = listen()

    if "youtube" in command:
        webbrowser.open("https://youtube.com")
        speak("Opening YouTube")

    elif "google" in command:
        webbrowser.open("https://google.com")
        speak("Opening Google")

    elif "time" in command:
        current_time = datetime.now().strftime("%H:%M")
        speak(f"The time is {current_time}")

    elif "exit" in command:
        speak("Goodbye")
        break

    elif command != "":

        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": command}
            ]
        )

        reply = response.choices[0].message.content

        speak(reply)