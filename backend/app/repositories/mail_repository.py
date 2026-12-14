from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.db_models import SuratMasuk


class MailRepository:
    """Lapisan akses data tabel surat_masuk."""

    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, mail_id: int) -> Optional[SuratMasuk]:
        return self.db.query(SuratMasuk).filter(SuratMasuk.id == mail_id).first()

    def get_by_nomor_surat(self, nomor_surat: str) -> Optional[SuratMasuk]:
        return self.db.query(SuratMasuk).filter(SuratMasuk.nomor_surat == nomor_surat).first()

    def list_mails(
        self,
        kategori: Optional[str] = None,
        status_verifikasi: Optional[str] = None,
        owner_id: Optional[int] = None,
        skip: int = 0,
        limit: int = 100,
    ) -> List[SuratMasuk]:
        query = self.db.query(SuratMasuk)
        if owner_id is not None:
            query = query.filter(SuratMasuk.created_by == owner_id)
        if kategori:
            query = query.filter(SuratMasuk.kategori_final == kategori)
        if status_verifikasi:
            query = query.filter(SuratMasuk.status_verifikasi == status_verifikasi)
        return query.order_by(SuratMasuk.id.desc()).offset(skip).limit(limit).all()

    def create(self, mail: SuratMasuk) -> SuratMasuk:
        self.db.add(mail)
        self.db.commit()
        self.db.refresh(mail)
        return mail

    def update(self, mail: SuratMasuk) -> SuratMasuk:
        self.db.commit()
        self.db.refresh(mail)
        return mail
