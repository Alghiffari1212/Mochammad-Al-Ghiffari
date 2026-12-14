from typing import Dict, List, Optional
from sqlalchemy import func
from sqlalchemy.orm import Session
from app.models.db_models import Penduduk, SuratKeterangan, SuratMasuk, SystemLog


class CertificateRepository:
    """Lapisan akses data tabel surat_keterangan dan agregasi laporan pimpinan."""

    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, cert_id: int) -> Optional[SuratKeterangan]:
        return self.db.query(SuratKeterangan).filter(SuratKeterangan.id == cert_id).first()

    def get_by_nomor(self, nomor_surat: str) -> Optional[SuratKeterangan]:
        return self.db.query(SuratKeterangan).filter(SuratKeterangan.nomor_surat == nomor_surat).first()

    def list_certificates(self, owner_id: Optional[int] = None, skip: int = 0, limit: int = 100) -> List[SuratKeterangan]:
        query = self.db.query(SuratKeterangan)
        if owner_id is not None:
            query = query.filter(SuratKeterangan.created_by == owner_id)
        return query.order_by(SuratKeterangan.id.desc()).offset(skip).limit(limit).all()

    def create(self, cert: SuratKeterangan) -> SuratKeterangan:
        self.db.add(cert)
        self.db.commit()
        self.db.refresh(cert)
        return cert

    def get_summary_metrics(self) -> Dict:
        total_surat = self.db.query(func.count(SuratMasuk.id)).scalar() or 0
        cat_rows = (
            self.db.query(SuratMasuk.kategori_final, func.count(SuratMasuk.id))
            .group_by(SuratMasuk.kategori_final)
            .all()
        )
        surat_per_kategori = {(cat or "BELUM_TERVERIFIKASI"): count for cat, count in cat_rows}
        total_penduduk_aktif = (
            self.db.query(func.count(Penduduk.id))
            .filter(Penduduk.status_kependudukan == "AKTIF")
            .scalar()
            or 0
        )
        total_surat_ket = self.db.query(func.count(SuratKeterangan.id)).scalar() or 0
        avg_latency = (
            self.db.query(func.avg(SystemLog.latency_ms))
            .filter(SystemLog.module_name == "AI_CLASSIFIER")
            .scalar()
            or 0.0
        )
        return {
            "total_surat_masuk": total_surat,
            "surat_per_kategori": surat_per_kategori,
            "total_penduduk_aktif": total_penduduk_aktif,
            "total_surat_keterangan": total_surat_ket,
            "rata_rata_latency_ai_ms": round(float(avg_latency), 2),
        }
