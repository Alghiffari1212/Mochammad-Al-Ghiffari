from typing import List, Optional
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.db_models import User
from app.models.schemas import (
    CitizenCreateRequest,
    CitizenMutationCreateRequest,
    CitizenMutationResponse,
    CitizenResponse,
    CitizenUpdateRequest,
)
from app.services.citizen_service import CitizenService

router = APIRouter(prefix="/api/v1", tags=["Citizens"])


@router.get("/citizens", response_model=List[CitizenResponse])
def list_citizens(
    search: Optional[str] = None,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    return CitizenService(db).list_citizens(search=search)


@router.post("/citizens", response_model=CitizenResponse, status_code=status.HTTP_201_CREATED)
def create_citizen(
    payload: CitizenCreateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return CitizenService(db).create_citizen(payload, current_user)


@router.put("/citizens/{citizen_id}", response_model=CitizenResponse)
def update_citizen(
    citizen_id: int,
    payload: CitizenUpdateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return CitizenService(db).update_citizen(citizen_id, payload, current_user)


@router.post("/citizen-mutations", response_model=CitizenMutationResponse, status_code=status.HTTP_201_CREATED)
def create_citizen_mutation(
    payload: CitizenMutationCreateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return CitizenService(db).record_mutation(payload, current_user)
