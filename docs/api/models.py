"""
Pydantic v2 Data Contract & Validation Schemas
Sistem E-Arsip Digital & Administrasi Terintegrasi Berbasis AI

Disinkronkan 100% dengan components/schemas pada openapi.yaml dan entitas pada erd.md.
Acuan: SRS (PTM-02), User Stories (PTM-03), LLD Awal (PTM-04), LKP-PTM-05.
"""

from datetime import date, datetime
from enum import Enum
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, ConfigDict, Field, field_validator


# ==============================================================================
# 1. ENUMERATIONS (Sinkron dengan Constraint Bisnis & OpenAPI)
# ==============================================================================

class UserRole(str, Enum):
    ADMINISTRATOR = "administrator"
    PETUGAS_SEKRETARIAT = "petugas_sekretariat"
    PERANGKAT_DESA = "perangkat_desa"
    PIMPINAN = "pimpinan"


class MailCategory(str, Enum):
    """Empat kategori klasifikasi surat masuk (BR-01)."""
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


class GenderEnum(str, Enum):
    LAKI_LAKI = "L"
    PEREMPUAN = "P"


class CitizenStatus(str, Enum):
    AKTIF = "AKTIF"
    MENINGGAL = "MENINGGAL"
    PINDAH = "PINDAH"


class MutationType(str, Enum):
    KELAHIRAN = "KELAHIRAN"
    KEMATIAN = "KEMATIAN"
    PERPINDAHAN = "PERPINDAHAN"


class CertificateType(str, Enum):
    SKL = "SKL"  # Surat Keterangan Lahir
    SKM = "SKM"  # Surat Keterangan Meninggal
    SKP = "SKP"  # Surat Keterangan Pindah
    SKD = "SKD"  # Surat Keterangan Domisili


# ==============================================================================
# 2. AUTHENTICATION & USER MANAGEMENT SCHEMAS (FR-AUTH-01..04)
# ==============================================================================

class LoginRequest(BaseModel):
    username: str = Field(..., min_length=3, max_length=50, examples=["petugas.tu"])
    password: str = Field(..., min_length=6, examples=["Rahasia123"])


class UserCreateRequest(BaseModel):
    name: str = Field(..., min_length=2, max_length=100, examples=["Ahmad Fauzi"])
    username: str = Field(..., min_length=3, max_length=50, examples=["perangkat.desa01"])
    password: str = Field(..., min_length=6, examples=["DesaMaju2026"])
    role: UserRole


class UserPublic(BaseModel):
    """Skema respons aman tanpa mengekspos password_hash (NFR-SEC-01)."""
    model_config = ConfigDict(from_attributes=True)

    id: int = Field(..., gt=0)
    name: str
    username: str
    role: UserRole
    is_active: bool = True
    created_at: datetime


class LoginResponse(BaseModel):
    status: str = "success"
    message: str = "Login berhasil"
    access_token: str
    user: UserPublic


# ==============================================================================
# 3. AI CLASSIFICATION & INCOMING MAIL SCHEMAS (FR-SRT-01..05, FR-AI-01..10)
# ==============================================================================

class AIClassificationRequest(BaseModel):
    teks_surat: str = Field(..., min_length=1, description="Teks mentah surat untuk preprocessing dan K-NN")
    k_parameter: int = Field(default=14, ge=14, le=14, description="Dikunci pada K=14 (BR-05)")

    @field_validator("teks_surat")
    @classmethod
    def strip_and_validate_text(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("teks_surat tidak boleh hanya berisi spasi kosong")
        return cleaned


class AIClassificationResult(BaseModel):
    predicted_category: Optional[MailCategory] = None
    confidence_score: float = Field(..., ge=0.0, le=1.0, description="Skor keyakinan voting K=14 (0.0 - 1.0)")
    k_parameter: int = Field(default=14)
    is_fallback: bool = False
    fallback_reason: Optional[FallbackReason] = None
    latency_ms: int = Field(..., ge=0, description="Waktu eksekusi inferensi dalam ms (Target <= 5000 ms)")

    @field_validator("confidence_score")
    @classmethod
    def validate_confidence_range(cls, value: float) -> float:
        if not (0.0 <= value <= 1.0):
            raise ValueError("confidence_score harus berada di antara 0.0 dan 1.0")
        return round(value, 4)


class IncomingMailCreateRequest(BaseModel):
    nomor_surat: str = Field(..., min_length=1, max_length=100, examples=["005/124/415.32/2026"])
    tanggal_surat: date
    tanggal_diterima: date
    pengirim: str = Field(..., min_length=1, max_length=150)
    perihal: str = Field(..., min_length=1, max_length=255)
    teks_surat: Optional[str] = None


class IncomingMailResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int = Field(..., gt=0)
    nomor_surat: str
    tanggal_surat: date
    tanggal_diterima: date
    pengirim: str
    perihal: str
    teks_surat: Optional[str] = None
    file_path: Optional[str] = None
    kategori_ai: Optional[MailCategory] = None
    skor_confidence: Optional[float] = Field(default=None, ge=0.0, le=1.0)
    kategori_final: Optional[MailCategory] = None
    status_verifikasi: VerificationStatus
    ai_result: Optional[AIClassificationResult] = None
    created_at: datetime


class MailVerificationRequest(BaseModel):
    """Permintaan verifikasi atau koreksi kategori surat oleh petugas (FR-VER-01..04)."""
    kategori_final: MailCategory
    catatan_verifikasi: Optional[str] = Field(default=None, max_length=500)


# ==============================================================================
# 4. CIVIL ADMINISTRATION & MUTATION SCHEMAS (FR-PDD-01..08)
# ==============================================================================

class CitizenCreateRequest(BaseModel):
    nik: str = Field(..., pattern=r"^[0-9]{16}$", examples=["3517091205980001"])
    no_kk: str = Field(..., pattern=r"^[0-9]{16}$", examples=["3517090101100004"])
    nama_lengkap: str = Field(..., min_length=2, max_length=150)
    tempat_lahir: str = Field(..., min_length=2, max_length=100)
    tanggal_lahir: date
    jenis_kelamin: GenderEnum
    alamat: str = Field(..., min_length=5)
    rt: str = Field(..., min_length=1, max_length=5)
    rw: str = Field(..., min_length=1, max_length=5)
    agama: str = Field(..., min_length=2, max_length=30)
    status_perkawinan: str = Field(..., min_length=2, max_length=30)
    pekerjaan: str = Field(..., min_length=2, max_length=100)

    @field_validator("nik", "no_kk")
    @classmethod
    def validate_16_digits(cls, value: str) -> str:
        if len(value) != 16 or not value.isdigit():
            raise ValueError("NIK dan No. KK harus terdiri dari tepat 16 digit angka (BR-09)")
        return value


class CitizenResponse(CitizenCreateRequest):
    model_config = ConfigDict(from_attributes=True)

    id: int = Field(..., gt=0)
    status_kependudukan: CitizenStatus = CitizenStatus.AKTIF
    created_at: datetime


class MutationCreateRequest(BaseModel):
    penduduk_id: int = Field(..., gt=0)
    jenis_mutasi: MutationType
    tanggal_peristiwa: date
    keterangan: str = Field(..., min_length=3)
    alamat_tujuan: Optional[str] = None


class MutationResponse(MutationCreateRequest):
    model_config = ConfigDict(from_attributes=True)

    id: int = Field(..., gt=0)
    recorded_by: int = Field(..., gt=0)
    created_at: datetime


# ==============================================================================
# 5. CERTIFICATE GENERATION SCHEMAS (FR-SKL/SKM/SKP/SKD-01, FR-SRT-07)
# ==============================================================================

class CertificateCreateRequest(BaseModel):
    nomor_surat: str = Field(..., min_length=1, max_length=100, examples=["470/088/415.32.10/2026"])
    jenis_surat: CertificateType
    penduduk_id: int = Field(..., gt=0)
    tanggal_terbit: date
    keperluan: str = Field(..., min_length=3, max_length=255)
    data_tambahan: Optional[Dict[str, Any]] = None


class CertificateResponse(CertificateCreateRequest):
    model_config = ConfigDict(from_attributes=True)

    id: int = Field(..., gt=0)
    print_url: str
    created_at: datetime


# ==============================================================================
# 6. STANDARD ERROR RESPONSE SCHEMA
# ==============================================================================

class ErrorResponse(BaseModel):
    status: str = "error"
    error_code: str
    message: str
    details: Optional[List[str]] = None
