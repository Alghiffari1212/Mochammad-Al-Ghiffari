from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.db_models import MutasiPenduduk, Penduduk


class CitizenRepository:
    """Lapisan akses data tabel penduduk dan mutasi_penduduk."""

    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, citizen_id: int) -> Optional[Penduduk]:
        return self.db.query(Penduduk).filter(Penduduk.id == citizen_id).first()

    def get_by_nik(self, nik: str) -> Optional[Penduduk]:
        return self.db.query(Penduduk).filter(Penduduk.nik == nik).first()

    def list_citizens(self, search: Optional[str] = None, skip: int = 0, limit: int = 100) -> List[Penduduk]:
        query = self.db.query(Penduduk)
        if search:
            like_pattern = f"%{search}%"
            query = query.filter(
                (Penduduk.nik.like(like_pattern)) | (Penduduk.nama_lengkap.ilike(like_pattern))
            )
        return query.order_by(Penduduk.id.desc()).offset(skip).limit(limit).all()

    def create_citizen(self, citizen: Penduduk) -> Penduduk:
        self.db.add(citizen)
        self.db.commit()
        self.db.refresh(citizen)
        return citizen

    def update_citizen(self, citizen: Penduduk) -> Penduduk:
        self.db.commit()
        self.db.refresh(citizen)
        return citizen

    def create_mutation(self, mutation: MutasiPenduduk) -> MutasiPenduduk:
        self.db.add(mutation)
        self.db.commit()
        self.db.refresh(mutation)
        return mutation
