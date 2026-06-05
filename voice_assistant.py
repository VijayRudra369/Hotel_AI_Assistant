import speech_recognition as sr
import pyttsx3
import re

from orchestrator import route_query

recognizer = sr.Recognizer()


# ---------------- SPEAK ----------------

def speak(text):

    try:

        print("\nAssistant:", text)

        engine = pyttsx3.init()

        engine.say(str(text))

        engine.runAndWait()

        engine.stop()

    except Exception as e:

        print("Speech Error:", e)


# ---------------- LISTEN ----------------

def listen():

    with sr.Microphone() as source:

        print("\nListening...")

        recognizer.adjust_for_ambient_noise(
            source,
            duration=1
        )

        audio = recognizer.listen(
            source,
            timeout=10,
            phrase_time_limit=10
        )

    text = recognizer.recognize_google(audio)

    print("You:", text)

    return text


# ---------------- MAIN ----------------

speak("Welcome to Hotel AI Assistant")

while True:

    try:

        question = listen()

        q = question.lower()

        if "exit" in q or "bye" in q:

            speak("Goodbye")

            break

        answer = route_query(question)

        speak(answer)

    except Exception as e:

        speak(f"Error: {e}")