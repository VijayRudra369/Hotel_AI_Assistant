import chromadb

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_collection("hotel")

results = collection.query(
    query_texts=["When is check in?"],
    n_results=1
)

print(results)