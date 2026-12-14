from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user, require_roles
from app.models.db_models import User
from app.models.schemas import (
    ClassificationRequest,
    ClassificationResult,
    TrainingDatasetCreateRequest,
    TrainingDatasetResponse,
)
from app.repositories.ai_repository import AIRepository
from app.services.ai_service import AIService

router = APIRouter(prefix="/api/v1", tags=["AI"])


@router.post("/predictions/classify", response_model=ClassificationResult)
def classify_incoming_mail(
    payload: ClassificationRequest,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    """Endpoint inferensi AI dengan sanitasi input teks dan fallback manual otomatis."""
    return AIService(db).classify_text(payload.teks_surat, k_neighbors=payload.k_neighbors)


@router.get("/training-datasets", response_model=List[TrainingDatasetResponse])
def list_training_datasets(
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    return AIRepository(db).get_all_datasets()


@router.post("/training-datasets", response_model=TrainingDatasetResponse, status_code=status.HTTP_201_CREATED)
def add_training_dataset(
    payload: TrainingDatasetCreateRequest,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(["administrator", "petugas_sekretariat"])),
):
    return AIService(db).add_training_document(payload)
