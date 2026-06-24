
from sentence_transformers import SentenceTransformer

embedding_model = SentenceTransformer("./models/all-MiniLM-L6-v2",device="cpu")
