"""
Cache semantico: si una query es muy parecida a una ya respondida,
devuelve la respuesta cacheada sin llamar al LLM.

MVP usa almacenamiento en memoria + sentence-transformers local.
Para produccion: migrar a DynamoDB/Pinecone/pgvector.
"""

import json
import os
import time
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Optional

import numpy as np
from sentence_transformers import SentenceTransformer


@dataclass
class CacheEntry:
    query: str
    response: str
    embedding: list
    timestamp: float
    hit_count: int = 0


class SemanticCache:
    """
    Cache semantico simple. Para produccion reemplazar backend
    por DynamoDB/pgvector manteniendo la misma interfaz.
    """

    def __init__(
        self,
        similarity_threshold: float = 0.92,
        model_name: str = "all-MiniLM-L6-v2",
        persist_path: Optional[str] = "cache_data/cache.json",
    ):
        self.threshold = similarity_threshold
        self.model = SentenceTransformer(model_name)
        self.persist_path = persist_path
        self.entries: list[CacheEntry] = []
        self._load()

    def _load(self):
        if self.persist_path and Path(self.persist_path).exists():
            with open(self.persist_path) as f:
                data = json.load(f)
                self.entries = [CacheEntry(**e) for e in data]

    def _save(self):
        if self.persist_path:
            Path(self.persist_path).parent.mkdir(parents=True, exist_ok=True)
            with open(self.persist_path, "w") as f:
                json.dump([asdict(e) for e in self.entries], f)

    def _embed(self, text: str) -> np.ndarray:
        return self.model.encode(text, convert_to_numpy=True)

    def _cosine_similarity(self, a: np.ndarray, b: np.ndarray) -> float:
        return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

    def get(self, query: str) -> Optional[str]:
        """Busca una respuesta cacheada similar. Retorna None si no hay hit."""
        if not self.entries:
            return None

        query_emb = self._embed(query)
        best_score = -1.0
        best_entry = None

        for entry in self.entries:
            score = self._cosine_similarity(query_emb, np.array(entry.embedding))
            if score > best_score:
                best_score = score
                best_entry = entry

        if best_entry and best_score >= self.threshold:
            best_entry.hit_count += 1
            self._save()
            return best_entry.response

        return None

    def put(self, query: str, response: str):
        """Guarda una nueva entrada en el cache."""
        emb = self._embed(query).tolist()
        entry = CacheEntry(
            query=query,
            response=response,
            embedding=emb,
            timestamp=time.time(),
        )
        self.entries.append(entry)
        self._save()

    def stats(self) -> dict:
        total_hits = sum(e.hit_count for e in self.entries)
        return {
            "total_entries": len(self.entries),
            "total_hits": total_hits,
            "hit_rate_estimated": total_hits / (total_hits + len(self.entries))
            if self.entries else 0,
        }
