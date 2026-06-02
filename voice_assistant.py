import speech_recognition as sr
import pyttsx3
import mysql.connector
import chromadb
import ollama
import re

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

# ---------------- MYSQL ----------------

def save_booking(name, room):

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Vijay@369",
        database="hotel"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO bookings
        (guest_name, room_number)
        VALUES (%s,%s)
        """,
        (name, room)
    )

    conn.commit()
    conn.close()

    return f"Room {room} booked for {name}"

# ---------------- CHROMA ----------------

def hotel_info(question):

    client = chromadb.PersistentClient(
        path="./chroma_db"
    )

    collection = client.get_collection(
        "hotel_info"
    )

    result = collection.query(
        query_texts=[question],
        n_results=1
    )

    context = result["documents"][0][0]

    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": f"""
                Context:
                {context}

                Question:
                {question}
                """
            }
        ]
    )

    return response["message"]["content"]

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

        match = re.search(
            r'room(?:\s+number)?\s+(\d+)\s+for\s+(.+)',
            q
        )

        if match:

            room = match.group(1)

            name = match.group(2).title()

            answer = save_booking(
                name,
                room
            )

            speak(answer)

            continue

        answer = hotel_info(question)

        speak(answer)

    except Exception as e:

        speak(f"Error. {e}")