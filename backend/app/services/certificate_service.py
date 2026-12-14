from typing import Dict, List
from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.db_models import SuratKeterangan, User
from app.models.schemas import CertificateCreateRequest
from app.repositories.certificate_repository import CertificateRepository
from app.repositories.citizen_repository import CitizenRepository


class CertificateService:
    """Service penerbitan surat keterangan (SKL, SKM, SKP, SKD) dan laporan pimpinan."""

    def __init__(self, db: Session):
        self.repo = CertificateRepository(db)
        self.citizen_repo = CitizenRepository(db)

    def list_certificates(self, current_user: User) -> List[SuratKeterangan]:
        privileged_roles = {"administrator", "perangkat_desa", "pimpinan"}
        owner_filter = None if current_user.role in privileged_roles else current_user.id
        return self.repo.list_certificates(owner_id=owner_filter)

    def create_certificate(self, payload: CertificateCreateRequest, current_user: User) -> SuratKeterangan:
        if self.repo.get_by_nomor(payload.nomor_surat):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Nomor surat keterangan '{payload.nomor_surat}' sudah digunakan (BR-10).",
            )
        citizen = self.citizen_repo.get_by_id(payload.penduduk_id)
        if not citizen:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Data penduduk pemohon tidak ditemukan.")

        cert = SuratKeterangan(
            nomor_surat=payload.nomor_surat,
            jenis_surat=payload.jenis_surat.value,
            penduduk_id=payload.penduduk_id,
            tanggal_terbit=payload.tanggal_terbit,
            keperluan=payload.keperluan,
            data_tambahan=payload.data_tambahan,
            created_by=current_user.id,
        )
        return self.repo.create(cert)

    def get_printable_certificate(self, cert_id: int, current_user: User) -> Dict:
        cert = self.repo.get_by_id(cert_id)
        if not cert:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Surat keterangan tidak ditemukan.")
        privileged_roles = {"administrator", "perangkat_desa", "pimpinan"}
        if current_user.role not in privileged_roles and cert.created_by != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Akses ditolak (Anti-BOLA): Anda tidak berhak mencetak dokumen surat ini.",
            )
        citizen = self.citizen_repo.get_by_id(cert.penduduk_id)
        return {
            "certificate_id": cert.id,
            "nomor_surat": cert.nomor_surat,
            "jenis_surat": cert.jenis_surat,
            "tanggal_terbit": str(cert.tanggal_terbit),
            "keperluan": cert.keperluan,
            "pemohon": {
                "nik": citizen.nik if citizen else "-",
                "nama_lengkap": citizen.nama_lengkap if citizen else "-",
                "alamat": citizen.alamat if citizen else "-",
            },
            "data_tambahan": cert.data_tambahan or {},
        }

    def get_summary(self) -> Dict:
        return self.repo.get_summary_metrics()
