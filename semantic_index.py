"""
Semantic Search با Qdrant + sentence-transformers (محلی)
"""
import httpx
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from sentence_transformers import SentenceTransformer
import uuid

# ═══════════════════════════════════════════════════════════
# Config
# ═══════════════════════════════════════════════════════════
STORE_URL = "http://localhost:5000"
VECTOR_SIZE = 384

# ═══════════════════════════════════════════════════════════
# Qdrant + Model
# ═══════════════════════════════════════════════════════════
qdrant = QdrantClient(":memory:")
print("⏳ Loading embedding model...")
model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
print("✅ Model loaded")

def get_embedding(text: str) -> list[float]:
    return model.encode(text).tolist()

# ═══════════════════════════════════════════════════════════
# Store
# ═══════════════════════════════════════════════════════════
async def get_all_products():
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{STORE_URL}/api/v1/products")
        r.raise_for_status()
        return r.json().get("products", [])

# ═══════════════════════════════════════════════════════════
# Index
# ═══════════════════════════════════════════════════════════
async def index_products():
    products = await get_all_products()
    print(f"📦 Found {len(products)} products")

    qdrant.recreate_collection(
        collection_name="products",
        vectors_config=VectorParams(size=VECTOR_SIZE, distance=Distance.COSINE),
    )

    points = []
    for p in products:
        text = f"{p['name']} - {p.get('description', '')}"
        embedding = get_embedding(text)

        variants = p.get("variants", [])
        min_price = min((v["price"] for v in variants), default=0)
        total_stock = sum(v.get("stock", 0) for v in variants)

        points.append(PointStruct(
            id=str(uuid.uuid5(uuid.NAMESPACE_DNS, p["id"])),
            vector=embedding,
            payload={
                "product_id": p["id"],
                "name": p["name"],
                "description": p.get("description", ""),
                "slug": p.get("slug", ""),
                "category_id": p.get("categoryId", ""),
                "min_price": min_price,
                "total_stock": total_stock,
            },
        ))

    qdrant.upsert(collection_name="products", points=points)
    print(f"✅ Indexed {len(points)} products")

# ═══════════════════════════════════════════════════════════
# Search
# ═══════════════════════════════════════════════════════════
async def semantic_search(query: str, n_results: int = 5, max_price: float = None):
    query_embedding = get_embedding(query)

    query_filter = None
    if max_price is not None:
        from qdrant_client.models import Filter, FieldCondition, Range
        query_filter = Filter(
            must=[
                FieldCondition(
                    key="min_price",
                    range=Range(lte=max_price),
                )
            ]
        )

    results = qdrant.query_points(
        collection_name="products",
        query=query_embedding,
        limit=n_results,
        query_filter=query_filter,
    ).points

    return [
        {
            "product_id": r.payload["product_id"],
            "name": r.payload["name"],
            "description": r.payload["description"],
            "slug": r.payload["slug"],
            "min_price": r.payload["min_price"],
            "total_stock": r.payload["total_stock"],
            "similarity": r.score,
        }
        for r in results
    ]

# ═══════════════════════════════════════════════════════════
# Main
# ═══════════════════════════════════════════════════════════
async def main():
    await index_products()

    queries = [
        "کفش ورزشی",
        "چیزی برای دویدن",
        "گوشی با دوربین خوب",
        "برای برنامه‌نویسی",
    ]
    for q in queries:
        print(f"\n🔍 Query: {q}")
        results = await semantic_search(q, n_results=3)
        for r in results:
            print(f"  • {r['name']} (similarity: {r['similarity']:.3f}, price: {r['min_price']})")

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())