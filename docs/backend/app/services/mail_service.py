from datetime import datetime, timezone
from typing import List, Optional

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.security import sanitize_ai_text
from app.models.db_models import SuratMasuk, User
from app.models.schemas import (
    IncomingMailCreateRequest,
    IncomingMailVerifyRequest,
    VerificationStatus,
)
from app.repositories.mail_repository import MailRepository
from app.services.ai_service import AIService


class MailService:
    """Service pengelolaan surat masuk dengan pencegahan celah BOLA/IDOR dan inferensi AI otomatis."""

    def __init__(self, db: Session):
        self.db = db
        self.repo = MailRepository(db)
        self.ai_service = AIService(db)

    def _check_object_access(self, mail: SuratMasuk, current_user: User) -> None:
        """OWASP API1:2023 Anti-BOLA: petugas hanya dapat mengakses arsip miliknya kecuali administrator/pimpinan."""
        privileged_roles = {"administrator", "pimpinan", "perangkat_desa"}
        if current_user.role not in privileged_roles and mail.created_by != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Akses ditolak (Anti-BOLA): Anda tidak memiliki kepemilikan atas dokumen surat ini.",
            )

    def list_mails(
        self,
        current_user: User,
        kategori: Optional[str] = None,
        status_verifikasi: Optional[str] = None,
    ) -> List[SuratMasuk]:
        privileged_roles = {"administrator", "pimpinan", "perangkat_desa"}
        owner_filter = None if current_user.role in privileged_roles else current_user.id
        return self.repo.list_mails(
            kategori=kategori,
            status_verifikasi=status_verifikasi,
            owner_id=owner_filter,
        )

    def get_mail_detail(self, mail_id: int, current_user: User) -> SuratMasuk:
        mail = self.repo.get_by_id(mail_id)
        if not mail:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Surat masuk tidak ditemukan.")
        self._check_object_access(mail, current_user)
        return mail

    def create_mail(self, payload: IncomingMailCreateRequest, current_user: User) -> SuratMasuk:
        if self.repo.get_by_nomor_surat(payload.nomor_surat):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Nomor surat '{payload.nomor_surat}' sudah tercatat di sistem (BR-10).",
            )

        sanitized_text = sanitize_ai_text(payload.teks_surat or "")
        kategori_ai = None
        skor_confidence = None
        kategori_final = payload.kategori_manual.value if payload.kategori_manual else None
        status_verif = VerificationStatus.PENDING.value

        if sanitized_text:
            ai_res = self.ai_service.classify_text(sanitized_text)
            if not ai_res.is_fallback and ai_res.predicted_category:
                kategori_ai = ai_res.predicted_category.value
                skor_confidence = ai_res.confidence_score
                if not kategori_final:
                    kategori_final = kategori_ai
            elif payload.kategori_manual:
                status_verif = VerificationStatus.MANUAL_FALLBACK.value

        new_mail = SuratMasuk(
            nomor_surat=payload.nomor_surat,
            tanggal_surat=payload.tanggal_surat,
            tanggal_diterima=payload.tanggal_diterima,
            pengirim=payload.pengirim,
            perihal=payload.perihal,
            teks_surat=sanitized_text or None,
            kategori_ai=kategori_ai,
            skor_confidence=skor_confidence,
            kategori_final=kategori_final,
            status_verifikasi=status_verif,
            created_by=current_user.id,
        )
        return self.repo.create(new_mail)

    def attach_file(self, mail_id: int, saved_path: str, current_user: User) -> SuratMasuk:
        mail = self.get_mail_detail(mail_id, current_user)
        mail.file_path = saved_path
        return self.repo.update(mail)

    def verify_mail(
        self, mail_id: int, payload: IncomingMailVerifyRequest, current_user: User
    ) -> SuratMasuk:
        mail = self.get_mail_detail(mail_id, current_user)
        mail.kategori_final = payload.kategori_final.value
        mail.status_verifikasi = payload.status_verifikasi.value
        mail.verified_by = current_user.id
        mail.verified_at = datetime.now(timezone.utc)
        return self.repo.update(mail)
