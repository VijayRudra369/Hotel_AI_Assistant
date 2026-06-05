from orchestrator import route_query
import mysql.connector
import chromadb
import ollama


# -------------------
# Booking Tool
# -------------------

def booking_tool(query):

    try:

        name = input("Guest Name: ")
        room = input("Room Number: ")

        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Vijay@369",
            database="hotel"
        )

        cursor = conn.cursor()

        sql = """
        INSERT INTO bookings
        (guest_name, room_number)
        VALUES (%s, %s)
        """

        cursor.execute(sql, (name, room))

        conn.commit()

        conn.close()

        return f"Room {room} booked for {name}"

    except Exception as e:
        return str(e)


# -------------------
# Hotel Information Tool
# -------------------

def hotel_info_tool(question):

    try:

        client = chromadb.PersistentClient(path="./chroma_db")

        collection = client.get_collection("hotel_info")

        result = collection.query(
            query_texts=[question],
            n_results=2
        )

        context = "\n".join(result["documents"][0])

        prompt = f"""
        Answer using hotel information.

        Context:
        {context}

        Question:
        {question}
        """

        response = ollama.chat(
            model="llama3",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]

    except Exception as e:
        return str(e)