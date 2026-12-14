from datetime import date, datetime
from enum import Enum
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, ConfigDict, Field, field_validator


class UserRole(str, Enum):
    ADMINISTRATOR = "administrator"
    PETUGAS_SEKRETARIAT = "petugas_sekretariat"
    PERANGKAT_DESA = "perangkat_desa"
    PIMPINAN = "pimpinan"


class MailCategory(str, Enum):
    INSTANSI = "Instansi"
    LEMBAGA = "Lembaga"
    MASYARAKAT = "Masyarakat"
    PRIBADI = "Pribadi"


class VerificationStatus(str, Enum):
    PENDING = "PENDING"
    VERIFIED = "VERIFIED"
    CORRECTED = "CORRECTED"
    MANUAL_FALLBACK = "MANUAL_FALLBACK"


class FallbackReason(str, Enum):
    EMPTY_TEXT = "EMPTY_TEXT"
    INSUFFICIENT_TRAINING_DATA = "INSUFFICIENT_TRAINING_DATA"
    TIMEOUT_EXCEEDED = "TIMEOUT_EXCEEDED"
    ZERO_SIMILARITY = "ZERO_SIMILARITY"


class Gender(str, Enum):
    L = "L"
    P = "P"


class CitizenStatus(str, Enum):
    AKTIF = "AKTIF"
    MENINGGAL = "MENINGGAL"
    PINDAH = "PINDAH"


class MutationType(str, Enum):
    KELAHIRAN = "KELAHIRAN"
    KEMATIAN = "KEMATIAN"
    PERPINDAHAN = "PERPINDAHAN"


class CertificateType(str, Enum):
    SKL = "SKL"
    SKM = "SKM"
    SKP = "SKP"
    SKD = "SKD"


# --- AUTH & USERS ---
class SignupRequest(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    username: str = Field(..., min_length=4, max_length=50, pattern=r"^[a-zA-Z0-9_.-]+$")
    email: str = Field(..., min_length=5, max_length=120, pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
    password: str = Field(..., min_length=8, max_length=128)
    role: UserRole = UserRole.PETUGAS_SEKRETARIAT


class LoginRequest(BaseModel):
    username: str = Field(..., min_length=3, max_length=120)
    password: str = Field(..., min_length=6, max_length=128)


class RefreshTokenRequest(BaseModel):
    refresh_token: str = Field(..., min_length=10)


class UserResponse(BaseModel):
    id: int
    name: str
    username: str
    email: Optional[str] = None
    role: UserRole
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class TokenPairResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int
    user: UserResponse


class UserCreateRequest(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    username: str = Field(..., min_length=4, max_length=50, pattern=r"^[a-zA-Z0-9_.-]+$")
    email: Optional[str] = Field(None, max_length=120)
    password: str = Field(..., min_length=8, max_length=128)
    role: UserRole
    is_active: bool = True


class UserUpdateRequest(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=100)
    role: Optional[UserRole] = None
    is_active: Optional[bool] = None
    password: Optional[str] = Field(None, min_length=8, max_length=128)


# --- AI CLASSIFICATION & TRAINING DATASETS ---
class ClassificationRequest(BaseModel):
    teks_surat: str = Field(..., max_length=15000)
    k_neighbors: int = Field(default=14, ge=1, le=50)


class NeighborDetail(BaseModel):
    kode_dokumen: str
    kategori: MailCategory
    similarity_score: float = Field(..., ge=0.0, le=1.0)


class ClassificationResult(BaseModel):
    predicted_category: Optional[MailCategory] = None
    confidence_score: Optional[float] = Field(None, ge=0.0, le=1.0)
    k_used: int = 14
    preprocessed_tokens: List[str] = Field(default_factory=list)
    top_neighbors: List[NeighborDetail] = Field(default_factory=list)
    latency_ms: int
    is_fallback: bool = False
    fallback_reason: Optional[FallbackReason] = None


class TrainingDatasetCreateRequest(BaseModel):
    kode_dokumen: str = Field(..., min_length=2, max_length=50)
    teks_mentah: str = Field(..., min_length=5, max_length=15000)
    kategori: MailCategory


class TrainingDatasetResponse(BaseModel):
    id: int
    kode_dokumen: str
    teks_mentah: str
    teks_preprocessed: str
    kategori: MailCategory
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# --- INCOMING MAILS ---
class IncomingMailCreateRequest(BaseModel):
    nomor_surat: str = Field(..., min_length=3, max_length=100)
    tanggal_surat: date
    tanggal_diterima: date
    pengirim: str = Field(..., min_length=2, max_length=150)
    perihal: str = Field(..., min_length=3, max_length=255)
    teks_surat: Optional[str] = Field(None, max_length=15000)
    kategori_manual: Optional[MailCategory] = None

    @field_validator("tanggal_diterima")
    @classmethod
    def check_dates(cls, v: date, info):
        tgl_surat = info.data.get("tanggal_surat")
        if tgl_surat and v < tgl_surat:
            raise ValueError("tanggal_diterima tidak boleh lebih awal dari tanggal_surat.")
        return v


class IncomingMailVerifyRequest(BaseModel):
    kategori_final: MailCategory
    status_verifikasi: VerificationStatus


class IncomingMailResponse(BaseModel):
    id: int
    nomor_surat: str
    tanggal_surat: date
    tanggal_diterima: date
    pengirim: str
    perihal: str
    teks_surat: Optional[str] = None
    file_path: Optional[str] = None
    kategori_ai: Optional[MailCategory] = None
    skor_confidence: Optional[float] = None
    kategori_final: Optional[MailCategory] = None
    status_verifikasi: VerificationStatus
    created_by: int
    verified_by: Optional[int] = None
    verified_at: Optional[datetime] = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# --- CITIZENS & MUTATIONS ---
class CitizenCreateRequest(BaseModel):
    nik: str = Field(..., pattern=r"^[0-9]{16}$")
    no_kk: str = Field(..., pattern=r"^[0-9]{16}$")
    nama_lengkap: str = Field(..., min_length=2, max_length=150)
    tempat_lahir: str = Field(..., min_length=2, max_length=100)
    tanggal_lahir: date
    jenis_kelamin: Gender
    alamat: str = Field(..., min_length=5)
    rt: str = Field(..., min_length=1, max_length=5)
    rw: str = Field(..., min_length=1, max_length=5)
    agama: str = Field(..., min_length=2, max_length=30)
    status_perkawinan: str = Field(..., min_length=2, max_length=30)
    pekerjaan: str = Field(..., min_length=2, max_length=100)


class CitizenUpdateRequest(BaseModel):
    nama_lengkap: Optional[str] = Field(None, min_length=2, max_length=150)
    alamat: Optional[str] = None
    rt: Optional[str] = None
    rw: Optional[str] = None
    status_perkawinan: Optional[str] = None
    pekerjaan: Optional[str] = None
    status_kependudukan: Optional[CitizenStatus] = None


class CitizenResponse(BaseModel):
    id: int
    nik: str
    no_kk: str
    nama_lengkap: str
    tempat_lahir: str
    tanggal_lahir: date
    jenis_kelamin: Gender
    alamat: str
    rt: str
    rw: str
    agama: str
    status_perkawinan: str
    pekerjaan: str
    status_kependudukan: CitizenStatus
    created_by: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class CitizenMutationCreateRequest(BaseModel):
    penduduk_id: int
    jenis_mutasi: MutationType
    tanggal_peristiwa: date
    keterangan: str = Field(..., min_length=3)
    alamat_tujuan: Optional[str] = None


class CitizenMutationResponse(BaseModel):
    id: int
    penduduk_id: int
    jenis_mutasi: MutationType
    tanggal_peristiwa: date
    keterangan: str
    alamat_tujuan: Optional[str] = None
    recorded_by: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# --- CERTIFICATES & REPORTS ---
class CertificateCreateRequest(BaseModel):
    nomor_surat: str = Field(..., min_length=3, max_length=100)
    jenis_surat: CertificateType
    penduduk_id: int
    tanggal_terbit: date
    keperluan: str = Field(..., min_length=3, max_length=255)
    data_tambahan: Optional[Dict[str, Any]] = None


class CertificateResponse(BaseModel):
    id: int
    nomor_surat: str
    jenis_surat: CertificateType
    penduduk_id: int
    tanggal_terbit: date
    keperluan: str
    data_tambahan: Optional[Dict[str, Any]] = None
    created_by: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class SummaryReportResponse(BaseModel):
    total_surat_masuk: int
    surat_per_kategori: Dict[str, int]
    total_penduduk_aktif: int
    total_surat_keterangan: int
    rata_rata_latency_ai_ms: float
