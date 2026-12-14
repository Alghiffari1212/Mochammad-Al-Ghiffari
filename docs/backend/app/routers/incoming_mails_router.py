import os
import uuid
from typing import List, Optional
from fastapi import APIRouter, Depends, File, UploadFile, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user, validate_upload_file
from app.models.db_models import User
from app.models.schemas import (
    IncomingMailCreateRequest,
    IncomingMailResponse,
    IncomingMailVerifyRequest,
)
from app.services.mail_service import MailService

router = APIRouter(prefix="/api/v1/incoming-mails", tags=["Incoming Mails"])


@router.get("", response_model=List[IncomingMailResponse])
def list_incoming_mails(
    kategori: Optional[str] = None,
    status_verifikasi: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return MailService(db).list_mails(current_user, kategori=kategori, status_verifikasi=status_verifikasi)


@router.post("", response_model=IncomingMailResponse, status_code=status.HTTP_201_CREATED)
def create_incoming_mail(
    payload: IncomingMailCreateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return MailService(db).create_mail(payload, current_user)


@router.get("/{mail_id}", response_model=IncomingMailResponse)
def get_incoming_mail(
    mail_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return MailService(db).get_mail_detail(mail_id, current_user)


@router.post("/{mail_id}/attachment", response_model=IncomingMailResponse)
async def upload_mail_attachment(
    mail_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Unggah lampiran surat masuk dengan validasi ukuran <= 5MB & MIME whitelist (OWASP API4)."""
    content = await validate_upload_file(file)
    os.makedirs("uploads", exist_ok=True)
    ext = os.path.splitext(file.filename or "doc.pdf")[1].lower() or ".bin"
    safe_name = f"{uuid.uuid4().hex}{ext}"
    saved_path = os.path.join("uploads", safe_name)
    with open(saved_path, "wb") as f:
        f.write(content)
    return MailService(db).attach_file(mail_id, saved_path, current_user)


@router.patch("/{mail_id}/verification", response_model=IncomingMailResponse)
def verify_incoming_mail(
    mail_id: int,
    payload: IncomingMailVerifyRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return MailService(db).verify_mail(mail_id, payload, current_user)
