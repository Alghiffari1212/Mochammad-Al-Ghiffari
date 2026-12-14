from typing import Dict, List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user, require_roles
from app.models.db_models import User
from app.models.schemas import (
    CertificateCreateRequest,
    CertificateResponse,
    SummaryReportResponse,
)
from app.services.certificate_service import CertificateService

router = APIRouter(prefix="/api/v1", tags=["Certificates & Reports"])


@router.get("/certificates", response_model=List[CertificateResponse])
def list_certificates(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return CertificateService(db).list_certificates(current_user)


@router.post("/certificates", response_model=CertificateResponse, status_code=status.HTTP_201_CREATED)
def create_certificate(
    payload: CertificateCreateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return CertificateService(db).create_certificate(payload, current_user)


@router.get("/certificates/{certificate_id}/print")
def print_certificate(
    certificate_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> Dict:
    return CertificateService(db).get_printable_certificate(certificate_id, current_user)


@router.get("/reports/summary", response_model=SummaryReportResponse)
def get_summary_report(
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(["administrator", "pimpinan", "perangkat_desa"])),
):
    return CertificateService(db).get_summary()
