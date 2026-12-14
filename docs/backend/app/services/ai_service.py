import math
import re
import time
from collections import Counter
from typing import Dict, List, Tuple

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.security import sanitize_ai_text
from app.models.db_models import DatasetLatih
from app.models.schemas import (
    ClassificationResult,
    FallbackReason,
    MailCategory,
    NeighborDetail,
    TrainingDatasetCreateRequest,
)
from app.repositories.ai_repository import AIRepository

settings = get_settings()

INDONESIAN_STOPWORDS = {
    "yang", "dan", "di", "ke", "dari", "pada", "dalam", "untuk", "dengan",
    "adalah", "ini", "itu", "atau", "sebagai", "oleh", "akan", "telah",
    "kepada", "yth", "nomor", "hal", "lampiran", "bersama", "surat", "kami",
    "saya", "bapak", "ibu", "saudara", "desa", "kecamatan", "kabupaten",
}

PREFIXES = ("meng", "meny", "men", "mem", "me", "peng", "peny", "pen", "pem", "di", "ter", "ke", "ber", "bel", "be", "per", "pel", "pe", "se")
SUFFIXES = ("kan", "an", "i", "lah", "kah", "nya", "ku", "mu")


def stem_nazief_adriani_lite(word: str) -> str:
    """Implementasi ringan aturan stemming Bahasa Indonesia Nazief & Adriani."""
    w = word.lower()
    if len(w) <= 4:
        return w
    for suf in SUFFIXES:
        if w.endswith(suf) and len(w) - len(suf) >= 4:
            w = w[: -len(suf)]
            break
    for pref in PREFIXES:
        if w.startswith(pref) and len(w) - len(pref) >= 4:
            w = w[len(pref) :]
            break
    return w


def preprocess_text(raw_text: str) -> List[str]:
    """Pipeline Text Mining: Sanitasi -> Case Folding -> Tokenisasi -> Stopword Removal -> Stemming."""
    sanitized = sanitize_ai_text(raw_text).lower()
    tokens = re.findall(r"[a-z]{3,}", sanitized)
    filtered = [stem_nazief_adriani_lite(t) for t in tokens if t not in INDONESIAN_STOPWORDS]
    return filtered


class AIService:
    """Service inferensi AI: TF-IDF + Cosine Similarity + K-NN (K=14) dengan mekanisme fallback."""

    def __init__(self, db: Session):
        self.repo = AIRepository(db)

    def add_training_document(self, payload: TrainingDatasetCreateRequest) -> DatasetLatih:
        if self.repo.get_by_kode(payload.kode_dokumen):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Kode dokumen latih '{payload.kode_dokumen}' sudah ada.",
            )
        sanitized_raw = sanitize_ai_text(payload.teks_mentah)
        tokens = preprocess_text(sanitized_raw)
        if not tokens:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="Teks dokumen latih tidak mengandung kata bermakna setelah preprocessing.",
            )
        doc = DatasetLatih(
            kode_dokumen=payload.kode_dokumen,
            teks_mentah=sanitized_raw,
            teks_preprocessed=" ".join(tokens),
            kategori=payload.kategori.value,
        )
        return self.repo.create_dataset(doc)

    def classify_text(self, raw_text: str, k_neighbors: int = 14) -> ClassificationResult:
        start_time = time.perf_counter()
        tokens = preprocess_text(raw_text)

        if not tokens:
            latency = int((time.perf_counter() - start_time) * 1000)
            self.repo.log_inference(latency, "FALLBACK_EMPTY_TEXT")
            return ClassificationResult(
                predicted_category=None,
                confidence_score=None,
                k_used=k_neighbors,
                preprocessed_tokens=[],
                top_neighbors=[],
                latency_ms=latency,
                is_fallback=True,
                fallback_reason=FallbackReason.EMPTY_TEXT,
            )

        corpus = self.repo.get_all_datasets()
        if len(corpus) < 1:
            latency = int((time.perf_counter() - start_time) * 1000)
            self.repo.log_inference(latency, "FALLBACK_NO_CORPUS")
            return ClassificationResult(
                predicted_category=None,
                confidence_score=None,
                k_used=k_neighbors,
                preprocessed_tokens=tokens[:30],
                top_neighbors=[],
                latency_ms=latency,
                is_fallback=True,
                fallback_reason=FallbackReason.INSUFFICIENT_TRAINING_DATA,
            )

        # Hitung TF-IDF & Cosine Similarity terhadap korpus latih
        docs_tokens = [doc.teks_preprocessed.split() for doc in corpus]
        all_docs = docs_tokens + [tokens]
        num_docs = len(all_docs)

        df: Counter = Counter()
        for doc_tok in all_docs:
            for term in set(doc_tok):
                df[term] += 1

        idf: Dict[str, float] = {
            term: math.log((num_docs + 1) / (freq + 1)) + 1.0 for term, freq in df.items()
        }

        def to_tfidf(doc_tok: List[str]) -> Dict[str, float]:
            tf = Counter(doc_tok)
            total = max(len(doc_tok), 1)
            return {t: (c / total) * idf.get(t, 0.0) for t, c in tf.items()}

        query_vec = to_tfidf(tokens)
        query_norm = math.sqrt(sum(v * v for v in query_vec.values()))

        scored_neighbors: List[Tuple[float, DatasetLatih]] = []
        for idx, doc in enumerate(corpus):
            doc_vec = to_tfidf(docs_tokens[idx])
            doc_norm = math.sqrt(sum(v * v for v in doc_vec.values()))
            if query_norm == 0.0 or doc_norm == 0.0:
                sim = 0.0
            else:
                dot = sum(query_vec.get(t, 0.0) * doc_vec.get(t, 0.0) for t in query_vec)
                sim = max(0.0, min(1.0, dot / (query_norm * doc_norm)))
            scored_neighbors.append((sim, doc))

        scored_neighbors.sort(key=lambda x: x[0], reverse=True)
        effective_k = min(k_neighbors, len(scored_neighbors))
        top_k = scored_neighbors[:effective_k]

        latency = int((time.perf_counter() - start_time) * 1000)
        if latency > settings.AI_TIMEOUT_MS:
            self.repo.log_inference(latency, "FALLBACK_TIMEOUT")
            return ClassificationResult(
                predicted_category=None,
                confidence_score=None,
                k_used=effective_k,
                preprocessed_tokens=tokens[:30],
                top_neighbors=[],
                latency_ms=latency,
                is_fallback=True,
                fallback_reason=FallbackReason.TIMEOUT_EXCEEDED,
            )

        if all(sim == 0.0 for sim, _ in top_k):
            self.repo.log_inference(latency, "FALLBACK_ZERO_SIMILARITY")
            return ClassificationResult(
                predicted_category=None,
                confidence_score=None,
                k_used=effective_k,
                preprocessed_tokens=tokens[:30],
                top_neighbors=[],
                latency_ms=latency,
                is_fallback=True,
                fallback_reason=FallbackReason.ZERO_SIMILARITY,
            )

        votes = Counter(doc.kategori for _, doc in top_k)
        winner_cat, winner_count = votes.most_common(1)[0]
        confidence = round(winner_count / effective_k, 4)

        neighbor_details = [
            NeighborDetail(
                kode_dokumen=doc.kode_dokumen,
                kategori=MailCategory(doc.kategori),
                similarity_score=round(sim, 4),
            )
            for sim, doc in top_k[:5]
        ]

        self.repo.log_inference(latency, "SUCCESS")
        return ClassificationResult(
            predicted_category=MailCategory(winner_cat),
            confidence_score=confidence,
            k_used=effective_k,
            preprocessed_tokens=tokens[:30],
            top_neighbors=neighbor_details,
            latency_ms=latency,
            is_fallback=False,
            fallback_reason=None,
        )
