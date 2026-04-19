from pinecone import Pinecone, ServerlessSpec
from openai import OpenAI

# ✅ Initialize clients
pc = Pinecone(api_key="pcsk_4VMBb1_7Azkh9isAwAfdJtLRqHyoP3pkJPAvC6ZzzvjVVGMH92UFgWxtZrDDzHwsCemu4C")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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"
)

INDEX_NAME = "cars-index"

# ✅ Create index if not exists
if INDEX_NAME not in pc.list_indexes().names():
    pc.create_index(
        name=INDEX_NAME,
        dimension=1536,
        metric="cosine",
        spec=ServerlessSpec(
            cloud="aws",
            region="us-east-1"
        )
    )

index = pc.Index(INDEX_NAME)


# 🔹 Generate embedding
def get_embedding(text):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return response.data[0].embedding


# 🔹 Convert DB row → meaningful text
def build_car_text(car):
    return (
        f"{car['brand']} {car['model']} {car['year']} "
        f"{car.get('type', '')} "
        f"comfortable car, good for long drives, "
        f"mileage {car['mileage']} mpg, price {car['price']}"
    )


# 🔹 Insert data into Pinecone
def upsert_cars(cars):
    vectors = []

    for car in cars:
        text = build_car_text(car)
        embedding = get_embedding(text)

        vectors.append({
            "id": str(car["id"]),
            "values": embedding,
            "metadata": {
                "brand": car["brand"],
                "model": car["model"],
                "price": car["price"],
                "mileage": car["mileage"],
                "year": car["year"],
                "type": car.get("type", ""),
                "text": text
            }
        })

    index.upsert(vectors)


# 🔹 Semantic search
def semantic_search(query):
    query_embedding = get_embedding(query)

    results = index.query(
        vector=query_embedding,
        top_k=5,
        include_metadata=True
    )

    matches = []

    for match in results["matches"]:
        matches.append(match["metadata"])

    return matches