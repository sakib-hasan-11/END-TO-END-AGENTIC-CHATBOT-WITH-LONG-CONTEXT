import time

import numpy as np
from core.embedding_loader import embedding_model
from utils.memory_prototypes import MEMORY_PROTOTYPES

from services.redis_services import (
    load_prototype_embeddings,
    save_prototype_embeddings,
)


class PrototypeClassifier:
    def __init__(self):
        self.embedding_model = embedding_model

        prototype_embeddings = load_prototype_embeddings()

        if prototype_embeddings is None:
            print("creating prototype embeddings")

            prototype_embeddings = self.embedding_model.encode(
                MEMORY_PROTOTYPES, convert_to_numpy=True, normalize_embeddings=True
            )

            # save_prototype_embeddings(prototype_embeddings)
            save_prototype_embeddings(prototype_embeddings.tolist())
            print('prototypes saved to redis')
        else:
            print("load prototype embeddings into RAM from redis")

        self.prototype_embeddings = np.asarray(
            prototype_embeddings,
            dtype=np.float32,
        )


    # public module

    def needs_memory(
        self,
        user_query: str,
        threshold: float = 0.8,
    ):
        t0 = time.perf_counter()

        query_embedding = self.embedding_model.encode(
            user_query,
            convert_to_numpy=True,
            normalize_embeddings=True,
        ).astype(np.float32)

        t1 = time.perf_counter()

        score = self._highest_similarity(query_embedding)

        t2 = time.perf_counter()

        print("=" * 50)
        print(f"Embedding      : {(t1 - t0) * 1000:.2f} ms")
        print(f"Similarity     : {(t2 - t1) * 1000:.2f} ms")
        print(f"Total          : {(t2 - t0) * 1000:.2f} ms")
        print("=" * 50)

        return (
            score >= threshold,
            float(score),
            query_embedding
        )

    # private modules


    def _highest_similarity(
        self,
        query_embedding,
    ):
        # query_embedding /= np.linalg.norm(query_embedding)

        scores = self.prototype_embeddings @ query_embedding

        return float(np.max(scores))
