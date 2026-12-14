from typing import List, Optional
from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.db_models import MutasiPenduduk, Penduduk, User
from app.models.schemas import (
    CitizenCreateRequest,
    CitizenMutationCreateRequest,
    CitizenStatus,
    CitizenUpdateRequest,
    MutationType,
)
from app.repositories.citizen_repository import CitizenRepository


class CitizenService:
    """Service manajemen data kependudukan dan pencatatan mutasi otomatis."""

    def __init__(self, db: Session):
        self.repo = CitizenRepository(db)

    def list_citizens(self, search: Optional[str] = None) -> List[Penduduk]:
        return self.repo.list_citizens(search=search)

    def create_citizen(self, payload: CitizenCreateRequest, current_user: User) -> Penduduk:
        if self.repo.get_by_nik(payload.nik):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"NIK '{payload.nik}' sudah terdaftar di basis data kependudukan (BR-09).",
            )
        citizen = Penduduk(
            nik=payload.nik,
            no_kk=payload.no_kk,
            nama_lengkap=payload.nama_lengkap,
            tempat_lahir=payload.tempat_lahir,
            tanggal_lahir=payload.tanggal_lahir,
            jenis_kelamin=payload.jenis_kelamin.value,
            alamat=payload.alamat,
            rt=payload.rt,
            rw=payload.rw,
            agama=payload.agama,
            status_perkawinan=payload.status_perkawinan,
            pekerjaan=payload.pekerjaan,
            status_kependudukan=CitizenStatus.AKTIF.value,
            created_by=current_user.id,
        )
        return self.repo.create_citizen(citizen)

    def update_citizen(self, citizen_id: int, payload: CitizenUpdateRequest, current_user: User) -> Penduduk:
        citizen = self.repo.get_by_id(citizen_id)
        if not citizen:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Data penduduk tidak ditemukan.")
        privileged_roles = {"administrator", "perangkat_desa", "pimpinan"}
        if current_user.role not in privileged_roles and citizen.created_by != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Akses ditolak (Anti-BOLA): Anda tidak berhak mengubah data penduduk ini.",
            )
        for field, value in payload.model_dump(exclude_unset=True).items():
            setattr(citizen, field, value.value if hasattr(value, "value") else value)
        return self.repo.update_citizen(citizen)

    def record_mutation(self, payload: CitizenMutationCreateRequest, current_user: User) -> MutasiPenduduk:
        citizen = self.repo.get_by_id(payload.penduduk_id)
        if not citizen:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Penduduk terkait mutasi tidak ditemukan.")

        if payload.jenis_mutasi == MutationType.KEMATIAN:
            citizen.status_kependudukan = CitizenStatus.MENINGGAL.value
            self.repo.update_citizen(citizen)
        elif payload.jenis_mutasi == MutationType.PERPINDAHAN:
            citizen.status_kependudukan = CitizenStatus.PINDAH.value
            self.repo.update_citizen(citizen)

        mutation = MutasiPenduduk(
            penduduk_id=payload.penduduk_id,
            jenis_mutasi=payload.jenis_mutasi.value,
            tanggal_peristiwa=payload.tanggal_peristiwa,
            keterangan=payload.keterangan,
            alamat_tujuan=payload.alamat_tujuan,
            recorded_by=current_user.id,
        )
        return self.repo.create_mutation(mutation)
