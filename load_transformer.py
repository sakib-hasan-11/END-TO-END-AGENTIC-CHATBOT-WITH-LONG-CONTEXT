from sentence_transformers import SentenceTransformer

model = SentenceTransformer("./models/all-MiniLM-L6-v2")

texts = [
    "Hello world",
    "This is an embedding example."
]

embeddings = model.encode(
    texts,
    convert_to_numpy=True,
    normalize_embeddings=True
)

print(embeddings.shape)