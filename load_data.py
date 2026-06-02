import chromadb

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="hotel_info"
)

with open("hotel_info.txt", "r") as f:

    text = f.read()

collection.add(
    documents=[text],
    ids=["1"]
)

print("Hotel data loaded")